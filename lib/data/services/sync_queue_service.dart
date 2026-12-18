import 'dart:convert';
import 'package:dio/dio.dart';
import 'package:flutter/foundation.dart';
import '../local/daos/sync_queue_dao.dart';
import '../models/sync_queue_item.dart';
import '../api/api_client.dart';
import '../local/preferences/app_preferences.dart';
import '../auth/alpha_auth_session.dart';
import '../remote/mongo/vocab_api_helpers.dart';

class SyncDrainSummary {
  final int pushedCount;
  final int remainingPendingCount;
  final int quarantinedCount;
  final bool stoppedByTransientError;
  final String? lastError;

  const SyncDrainSummary({
    this.pushedCount = 0,
    this.remainingPendingCount = 0,
    this.quarantinedCount = 0,
    this.stoppedByTransientError = false,
    this.lastError,
  });
}

class _PermanentSyncItemException implements Exception {
  final String message;
  const _PermanentSyncItemException(this.message);

  @override
  String toString() => message;
}

class _SyncReconciliationException implements Exception {
  final String message;
  const _SyncReconciliationException(this.message);

  @override
  String toString() => message;
}

class _SyncAccountChangedException implements Exception {
  const _SyncAccountChangedException();

  @override
  String toString() => 'Sync account changed';
}

class SyncQueueService {
  static const int defaultBatchSize = 100;
  static const int defaultMaxBatchesPerDrain = 50;

  final SyncQueueDao _syncQueueDao;
  final ApiClient? _apiClient;
  final AppPreferences _prefs;
  final bool _disableLocalQueue;
  final Dio? _dio;
  final int _batchSize;
  final int _maxBatchesPerDrain;
  bool _isSyncing = false;
  SyncDrainSummary? _lastSummary;

  SyncQueueService({
    SyncQueueDao? syncQueueDao,
    ApiClient? apiClient,
    AppPreferences? prefs,
    bool disableLocalQueue = kIsWeb,
    Dio? dio,
    int batchSize = defaultBatchSize,
    int maxBatchesPerDrain = defaultMaxBatchesPerDrain,
  })  : _syncQueueDao = syncQueueDao ?? SyncQueueDao(),
        _apiClient = disableLocalQueue || dio != null
            ? apiClient
            : (apiClient ?? ApiClient()),
        _dio = dio,
        _prefs = prefs ?? AppPreferences(),
        _disableLocalQueue = disableLocalQueue,
        _batchSize = batchSize,
        _maxBatchesPerDrain = maxBatchesPerDrain;

  SyncDrainSummary? get lastSummary => _lastSummary;

  Future<int> getPendingCount() async {
    if (_disableLocalQueue) return 0;
    return _syncQueueDao.getPendingCount();
  }

  Future<List<SyncQueueItem>> getQuarantinedItems() async {
    if (_disableLocalQueue) return const [];
    return _syncQueueDao.getQuarantinedItems();
  }

  Future<void> retryQuarantinedItem(String id) async {
    if (_disableLocalQueue) return;
    await _syncQueueDao.retryQuarantinedItem(id);
  }

  Future<void> discardQuarantinedItem(String id) async {
    if (_disableLocalQueue) return;
    await _syncQueueDao.discardQuarantinedItem(id);
  }

  /// Drain the sync queue across bounded batches and push changes to the backend.
  Future<SyncDrainSummary> syncPendingItems() async {
    if (_disableLocalQueue) return const SyncDrainSummary();
    if (_isSyncing) return _lastSummary ?? const SyncDrainSummary();
    final owner = AlphaAuthSession().userId;
    if (owner == null || owner.isEmpty) return const SyncDrainSummary();
    _isSyncing = true;

    int pushedCount = 0;
    int quarantinedCount = 0;
    bool stoppedByTransientError = false;
    bool stoppedByAccountSwitch = false;
    String? lastError;

    final blockedEntityIds = <String>{};
    final skippedItemIds = <String>{};
    final blockedSkippedItemIds = <String>{};
    int batchCount = 0;

    try {
      final existingQuarantined = await _syncQueueDao.getQuarantinedItems();
      for (final q in existingQuarantined) {
        blockedEntityIds.add(q.entityId);
      }

      while (batchCount < _maxBatchesPerDrain) {
        final pendingItems = await _syncQueueDao.getPendingItems(
          limit: _batchSize,
          excludeIds: skippedItemIds,
        );
        if (AlphaAuthSession().userId != owner) {
          stoppedByAccountSwitch = true;
          break;
        }
        if (pendingItems.isEmpty) break;

        batchCount++;
        bool madeProgress = false;

        debugPrint(
            'SyncQueueService: Draining batch $batchCount (${pendingItems.length} items)');

        for (final item in pendingItems) {
          if (AlphaAuthSession().userId != owner) {
            stoppedByAccountSwitch = true;
            break;
          }
          if (skippedItemIds.contains(item.id)) continue;

          final payload = SyncQueueDao.decodePayload(item.payload);
          if (payload[SyncQueueDao.ownerKey] != owner ||
              payload[SyncQueueDao.quarantinedKey] == true) {
            skippedItemIds.add(item.id);
            continue;
          }

          final parentDeckId = payload['deck_id']?.toString();
          if (blockedEntityIds.contains(item.entityId) ||
              (parentDeckId != null &&
                  parentDeckId.isNotEmpty &&
                  blockedEntityIds.contains(parentDeckId))) {
            blockedEntityIds.add(item.entityId);
            skippedItemIds.add(item.id);
            blockedSkippedItemIds.add(item.id);
            continue;
          }

          try {
            await _processItem(item, owner);
            // A known success acknowledges only this UUID, even after an account switch.
            await _syncQueueDao.delete(item.id);
            pushedCount++;
            madeProgress = true;
            if (AlphaAuthSession().userId != owner) {
              stoppedByAccountSwitch = true;
              break;
            }
          } catch (e) {
            debugPrint(
                'SyncQueueService: Failed to process item ${item.id}: $e');
            if (AlphaAuthSession().userId != owner ||
                e is _SyncAccountChangedException) {
              stoppedByAccountSwitch = true;
              break;
            }

            final message = _formatErrorMessage(e);
            lastError = message;

            if (_isPermanentClientError(e)) {
              await _syncQueueDao.markQuarantined(item.id, message);
              quarantinedCount++;
              madeProgress = true;
              // Causal blocking only flows parent->child (deck->flashcard) and
              // same-entity; never block a deck or sibling cards when one card fails.
              blockedEntityIds.add(item.entityId);
              continue;
            }

            // Transient error or conflict reconciliation failure:
            // break immediately to preserve queue ordering and retry later.
            stoppedByTransientError = true;
            break;
          }
        }

        if (stoppedByTransientError || stoppedByAccountSwitch || !madeProgress) {
          break;
        }
      }

      int remainingPendingCount = 0;
      if (!stoppedByAccountSwitch && AlphaAuthSession().userId == owner) {
        final remaining = await _syncQueueDao.getPendingItems(limit: 1000000);
        remainingPendingCount = remaining.where((item) {
          final payload = SyncQueueDao.decodePayload(item.payload);
          return payload[SyncQueueDao.ownerKey] == owner &&
              payload[SyncQueueDao.quarantinedKey] != true;
        }).length;
      }

      // Advance cursor ONLY when the active owner's pending queue is completely
      // drained and no transient abort or account switch occurred.
      if (!stoppedByTransientError &&
          !stoppedByAccountSwitch &&
          blockedSkippedItemIds.isEmpty &&
          remainingPendingCount == 0 &&
          pushedCount > 0 &&
          AlphaAuthSession().userId == owner) {
        await _prefs.setLastSyncCursor(DateTime.now());
      }

      final summary = SyncDrainSummary(
        pushedCount: pushedCount,
        remainingPendingCount: remainingPendingCount,
        quarantinedCount: quarantinedCount,
        stoppedByTransientError: stoppedByTransientError,
        lastError: lastError,
      );
      _lastSummary = summary;
      return summary;
    } finally {
      _isSyncing = false;
    }
  }

  bool _isPermanentClientError(Object error) {
    if (error is _PermanentSyncItemException) return true;
    if (error is _SyncReconciliationException) return false;
    if (error is _SyncAccountChangedException) return false;
    if (error is DioException) {
      final status = error.response?.statusCode;
      if (status == null) return false;
      if (status >= 500) return false;
      if (status == 401 ||
          status == 403 ||
          status == 408 ||
          status == 409 ||
          status == 429) {
        return false;
      }
      return status >= 400 && status < 500;
    }
    return false;
  }

  String _formatErrorMessage(Object error) {
    if (error is _PermanentSyncItemException) return error.message;
    if (error is _SyncReconciliationException) return error.message;
    if (error is DioException) {
      final status = error.response?.statusCode;
      final data = error.response?.data;
      String? detail;
      if (data is Map) {
        final raw = data['message'] ?? data['error'];
        if (raw != null && raw.toString().trim().isNotEmpty) {
          detail = raw.toString().trim();
        }
      }
      if (status != null) {
        return detail != null ? 'HTTP $status: $detail' : 'HTTP $status';
      }
      return error.message ?? error.type.name;
    }
    return error.toString();
  }

  Future<void> _processItem(SyncQueueItem item, String owner) async {
    String path = '';
    dynamic dataMap;

    if (item.payload != null && item.payload!.isNotEmpty) {
      try {
        dataMap = jsonDecode(item.payload!);
      } catch (e) {
        debugPrint(
            'SyncQueueService: Failed to decode payload for item ${item.id}: $e');
        throw _PermanentSyncItemException('Invalid JSON payload: $e');
      }
    }
    if (dataMap is Map) {
      SyncQueueDao.stripInternalMetadata(dataMap);
    }

    if (item.entityType == 'deck') {
      if (item.operation == 'CREATE') {
        path = '/vocab/my-decks';
      } else {
        path = '/vocab/my-decks/${item.entityId}';
      }
    } else if (item.entityType == 'flashcard') {
      if (item.operation == 'CREATE') {
        final deckId = dataMap != null ? dataMap['deck_id'] : null;
        if (deckId == null) {
          throw const _PermanentSyncItemException(
              'Cannot create flashcard: deck_id is missing from payload');
        }
        path = '/vocab/my-decks/$deckId/cards';
      } else if (item.operation == 'UPDATE') {
        final deckId = dataMap != null ? dataMap['deck_id'] : null;
        if (deckId == null) {
          throw const _PermanentSyncItemException(
              'Cannot update flashcard: deck_id is missing from payload');
        }
        path = '/vocab/my-decks/$deckId/cards/${item.entityId}';
      } else if (item.operation == 'DELETE') {
        path = '/vocab/my-decks/any/cards/${item.entityId}';
      }
    } else {
      throw _PermanentSyncItemException(
          'Unknown entityType: ${item.entityType}');
    }

    if (AlphaAuthSession().userId != owner) {
      throw const _SyncAccountChangedException();
    }
    final version = ApiClient().sessionVersion;
    final options = Options(extra: {
      'syncOwnerUserId': owner,
      'sessionVersion': version,
    });
    final dio = _dio ?? _apiClient!.dio;
    switch (item.operation) {
      case 'CREATE':
        // These API fields test against false, whereas SQLite stores 0/1.
        for (final key in ['share_image', 'auto_play_tts_on_flip']) {
          if (dataMap is Map && dataMap[key] is num) {
            dataMap[key] = dataMap[key] != 0;
          }
        }
        try {
          await dio.post(path, data: dataMap, options: options);
        } on DioException catch (e) {
          if (e.response?.statusCode != 409) rethrow;
          if (AlphaAuthSession().userId != owner ||
              ApiClient().sessionVersion != version) {
            throw const _SyncReconciliationException(
                'Session changed during CREATE 409 reconciliation');
          }
          final lookup = item.entityType == 'deck'
              ? '/vocab/my-decks/${item.entityId}'
              : '/vocab/my-decks/cards/${item.entityId}';
          final Response<dynamic> response;
          try {
            response = await dio.get(lookup, options: options);
          } on DioException catch (lookupError) {
            throw _SyncReconciliationException(
                'CREATE 409 reconciliation lookup failed (${lookupError.response?.statusCode ?? lookupError.type.name})');
          }
          final remote = unwrapApiMap(response.data);
          // ponytail: only identical persisted creates are acknowledged; actual
          // conflicts stay queued until a server idempotency contract exists.
          if (AlphaAuthSession().userId != owner ||
              ApiClient().sessionVersion != version ||
              remote == null ||
              !_matchesCreate(item, dataMap as Map, remote)) {
            throw const _SyncReconciliationException(
                'CREATE 409 remote entity mismatch');
          }
        }
        break;
      case 'UPDATE':
        await dio.put(path, data: dataMap, options: options);
        break;
      case 'DELETE':
        await dio.delete(path, options: options);
        break;
      default:
        throw _PermanentSyncItemException(
            'Unknown operation: ${item.operation}');
    }
  }

  bool _matchesCreate(SyncQueueItem item, Map payload, Map remote) {
    Object? comparable(String key, Object? value) {
      if (key == 'name' && item.entityType == 'deck') {
        return (value as String?)?.trim();
      }
      if (key == 'tags' && value is String && value.isNotEmpty) {
        return value.split(',').map((tag) => tag.trim()).join(',');
      }
      if (key == 'deck_id' || (key == 'id' && item.entityType == 'deck')) {
        return (value as String?)?.toUpperCase();
      }
      if (key == 'next_review_date' || key == 'last_review_date') {
        return value == null
            ? null
            : DateTime.parse(value as String).millisecondsSinceEpoch;
      }
      if (value is bool) return value ? 1 : 0;
      // Optional strings are persisted as null by the CREATE endpoints.
      if (value == '' &&
          const {
            'description',
            'source_card_id',
            'front_phonetic',
            'example',
            'notes',
            'image_url',
            'front_image_url',
            'back_image_url',
            'image_path',
            'category',
            'tags',
            'linked_public_deck_id',
            'published_deck_id',
            'front_fields',
            'back_fields',
          }.contains(key)) {
        return null;
      }
      return value;
    }

    if (payload['id'] != item.entityId || remote['id'] == null) return false;
    return payload.entries.every((entry) {
      final key = entry.key as String;
      if (key == 'created_at' || key == 'updated_at') return true;
      if (key == 'source_card_id' && !remote.containsKey('source_card_id')) {
        return true;
      }
      return remote.containsKey(key) &&
          comparable(key, entry.value) == comparable(key, remote[key]);
    });
  }
}
