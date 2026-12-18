import 'dart:convert';
import 'package:flutter/foundation.dart';
import 'package:sqflite/sqflite.dart';
import '../database/app_database.dart';
import '../../models/sync_queue_item.dart';
import '../../auth/alpha_auth_session.dart';

class CrossAccountMutationException implements Exception {
  final String entityType;
  final String entityId;
  final String expectedOwnerUserId;
  final String? actualOwnerUserId;

  const CrossAccountMutationException({
    required this.entityType,
    required this.entityId,
    required this.expectedOwnerUserId,
    required this.actualOwnerUserId,
  });

  @override
  String toString() =>
      'CrossAccountMutationException: Cannot mutate $entityType:$entityId owned by $expectedOwnerUserId as ${actualOwnerUserId ?? 'guest'}';
}

class SyncQueueDao {
  final AppDatabase _appDatabase;
  final Database? _database;

  SyncQueueDao({AppDatabase? appDatabase, Database? database})
      : _appDatabase = appDatabase ?? AppDatabase(),
        _database = database;

  Future<Database> get _db async => _database ?? await _appDatabase.database;

  static const ownerKey = '_sync_owner_user_id';
  static const quarantinedKey = '_sync_quarantined';
  static const errorKey = '_sync_error';
  static const failedAtKey = '_sync_failed_at';
  static const retryCountKey = '_sync_retry_count';

  static Map<String, dynamic> decodePayload(String? payload) {
    if (payload == null || payload.isEmpty) return <String, dynamic>{};
    try {
      final decoded = jsonDecode(payload);
      if (decoded is Map) return Map<String, dynamic>.from(decoded);
    } catch (_) {}
    return <String, dynamic>{};
  }

  static void stripInternalMetadata(Map payload) {
    payload.removeWhere((key, _) => key is String && key.startsWith('_sync_'));
  }

  static bool isQuarantined(SyncQueueItem item) =>
      decodePayload(item.payload)[quarantinedKey] == true;

  static String? quarantineError(SyncQueueItem item) =>
      decodePayload(item.payload)[errorKey] as String?;

  static DateTime? quarantineFailedAt(SyncQueueItem item) {
    final raw = decodePayload(item.payload)[failedAtKey];
    if (raw is! String || raw.isEmpty) return null;
    return DateTime.tryParse(raw);
  }

  static int quarantineRetryCount(SyncQueueItem item) =>
      (decodePayload(item.payload)[retryCountKey] as num?)?.toInt() ?? 0;

  /// Metadata stays in the existing queue payload, including durable ownership
  /// markers after delivery. Legacy/guest entities remain quarantined.
  Future<void> writeEntities(
      List<SyncQueueItem> items, Future<void> Function(Transaction txn) mutate,
      {required String? ownerUserId}) async {
    final db = await _db;
    await db.transaction((txn) async {
      await _assertOwnershipBeforeMutation(txn, items, ownerUserId);
      await mutate(txn);
      for (final item in items) {
        await _enqueue(txn, item, ownerUserId);
      }
    });
  }

  Future<void> _assertOwnershipBeforeMutation(
      DatabaseExecutor db, List<SyncQueueItem> items, String? ownerUserId) async {
    for (final item in items) {
      final markerId = 'owner:${item.entityType}:${item.entityId}';
      await _assertMarkerOwner(
        db,
        markerId: markerId,
        entityType: item.entityType,
        entityId: item.entityId,
        ownerUserId: ownerUserId,
      );

      if (item.operation == 'CREATE' && item.entityType == 'flashcard') {
        final data = decodePayload(item.payload);
        final deckId = data['deck_id']?.toString();
        if (deckId != null && deckId.isNotEmpty) {
          await _assertMarkerOwner(
            db,
            markerId: 'owner:deck:$deckId',
            entityType: 'deck',
            entityId: deckId,
            ownerUserId: ownerUserId,
          );
        }
      }
    }
  }

  Future<void> _assertMarkerOwner(
    DatabaseExecutor db, {
    required String markerId,
    required String entityType,
    required String entityId,
    required String? ownerUserId,
  }) async {
    final markers =
        await db.query('sync_queue', where: 'id = ?', whereArgs: [markerId]);
    if (markers.isEmpty) return;
    final existingOwner =
        decodePayload(markers.first['payload'] as String?)[ownerKey] as String?;
    if (existingOwner != null &&
        existingOwner.isNotEmpty &&
        existingOwner != ownerUserId) {
      throw CrossAccountMutationException(
        entityType: entityType,
        entityId: entityId,
        expectedOwnerUserId: existingOwner,
        actualOwnerUserId: ownerUserId,
      );
    }
  }

  Future<void> _enqueue(
      DatabaseExecutor db, SyncQueueItem item, String? origin) async {
    final data = item.payload == null
        ? <String, dynamic>{}
        : Map<String, dynamic>.from(jsonDecode(item.payload!) as Map);
    final markerId = 'owner:${item.entityType}:${item.entityId}';
    final markers =
        await db.query('sync_queue', where: 'id = ?', whereArgs: [markerId]);
    String? owner;
    if (markers.isNotEmpty) {
      owner = (jsonDecode(markers.first['payload'] as String) as Map)[ownerKey]
          as String?;
      if (owner != origin) owner = null;
    } else if (item.operation == 'CREATE') {
      owner = origin;
      if (item.entityType == 'flashcard') {
        final parents = await db.query('sync_queue',
            where: 'id = ?', whereArgs: ['owner:deck:${data['deck_id']}']);
        owner = parents.isEmpty
            ? null
            : (jsonDecode(parents.first['payload'] as String) as Map)[ownerKey]
                as String?;
        if (owner != origin) owner = null;
      }
    }
    data[ownerKey] = owner;
    final row = {...item.toMap(), 'payload': jsonEncode(data)};
    await db.insert(
        'sync_queue',
        {
          ...row,
          'id': markerId,
          'operation': 'OWNER',
          'payload': jsonEncode({ownerKey: owner})
        },
        conflictAlgorithm: ConflictAlgorithm.ignore);
    await db.insert('sync_queue', row,
        conflictAlgorithm: ConflictAlgorithm.abort);
  }

  Future<int> insert(SyncQueueItem item) async {
    if (kIsWeb) return 0;
    final owner = AlphaAuthSession().userId;
    final db = await _db;
    await db.transaction((txn) => _enqueue(txn, item, owner));
    return 1;
  }

  Future<List<SyncQueueItem>> _getItemsForCurrentOwner({
    required bool quarantined,
    int? limit,
    Set<String>? excludeIds,
  }) async {
    if (kIsWeb) return [];
    final owner = AlphaAuthSession().userId;
    if (owner == null || owner.isEmpty) return [];

    final db = await _db;
    final maps = await db.query(
      'sync_queue',
      where: 'operation != ?',
      whereArgs: ['OWNER'],
      orderBy: 'created_at ASC, rowid ASC',
    );
    final filtered = maps.map(SyncQueueItem.fromMap).where((item) {
      if (excludeIds != null && excludeIds.contains(item.id)) return false;
      try {
        final payload = jsonDecode(item.payload ?? '{}');
        if (payload is! Map) return false;
        if (payload[ownerKey] != owner) return false;
        final isItemQuarantined = payload[quarantinedKey] == true;
        return isItemQuarantined == quarantined;
      } catch (_) {
        return false;
      }
    });
    return limit == null ? filtered.toList() : filtered.take(limit).toList();
  }

  Future<List<SyncQueueItem>> getPendingItems({
    int limit = 100,
    Set<String>? excludeIds,
  }) =>
      _getItemsForCurrentOwner(
        quarantined: false,
        limit: limit,
        excludeIds: excludeIds,
      );

  Future<List<SyncQueueItem>> getQuarantinedItems() =>
      _getItemsForCurrentOwner(quarantined: true);

  Future<int> getPendingCount() async {
    if (kIsWeb) return 0;
    return (await _getItemsForCurrentOwner(quarantined: false)).length;
  }

  Future<int> getQuarantinedCount() async {
    if (kIsWeb) return 0;
    return (await _getItemsForCurrentOwner(quarantined: true)).length;
  }

  Future<void> markQuarantined(String id, String errorMessage) async {
    if (kIsWeb) return;
    final db = await _db;
    final rows = await db.query(
      'sync_queue',
      where: 'id = ? AND operation != ?',
      whereArgs: [id, 'OWNER'],
    );
    if (rows.isEmpty) return;

    final data = decodePayload(rows.first['payload'] as String?);
    data[quarantinedKey] = true;
    data[errorKey] = errorMessage;
    data[failedAtKey] = DateTime.now().toIso8601String();
    data[retryCountKey] = ((data[retryCountKey] as num?)?.toInt() ?? 0) + 1;

    await db.update(
      'sync_queue',
      {'payload': jsonEncode(data)},
      where: 'id = ? AND operation != ?',
      whereArgs: [id, 'OWNER'],
    );
  }

  Future<void> retryQuarantinedItem(String id) async {
    if (kIsWeb) return;
    final db = await _db;
    final rows = await db.query(
      'sync_queue',
      where: 'id = ? AND operation != ?',
      whereArgs: [id, 'OWNER'],
    );
    if (rows.isEmpty) return;

    final data = decodePayload(rows.first['payload'] as String?);
    data.remove(quarantinedKey);
    data.remove(errorKey);
    data.remove(failedAtKey);

    await db.update(
      'sync_queue',
      {'payload': jsonEncode(data)},
      where: 'id = ? AND operation != ?',
      whereArgs: [id, 'OWNER'],
    );
  }

  Future<int> discardQuarantinedItem(String id) async {
    if (kIsWeb) return 0;
    final db = await _db;
    return await db.delete(
      'sync_queue',
      where: 'id = ? AND operation != ?',
      whereArgs: [id, 'OWNER'],
    );
  }

  Future<int> delete(String id) async {
    if (kIsWeb) return 0;

    final db = await _db;
    return await db.delete(
      'sync_queue',
      where: 'id = ?',
      whereArgs: [id],
    );
  }

  Future<void> clearAll() async {
    if (kIsWeb) return;

    final db = await _db;
    await db.delete('sync_queue');
  }
}
