import 'dart:convert';
import 'dart:typed_data';
import 'package:dio/dio.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:flutter_dotenv/flutter_dotenv.dart';
import 'package:flutter_secure_storage/flutter_secure_storage.dart';
import 'package:shared_preferences/shared_preferences.dart';
import 'package:vocabflip/data/api/api_client.dart';
import 'package:vocabflip/data/auth/alpha_auth_session.dart';
import 'package:vocabflip/data/local/preferences/app_preferences.dart';
import 'package:vocabflip/data/local/daos/sync_queue_dao.dart';
import 'package:vocabflip/data/models/sync_queue_item.dart';
import 'package:vocabflip/data/models/deck.dart';
import 'package:vocabflip/data/models/flashcard.dart';
import 'package:vocabflip/data/services/sync_queue_service.dart';
import 'package:vocabflip/presentation/providers/sync_provider.dart';

void main() {
  setUp(() async {
    dotenv.testLoad(fileInput: 'API_URL=https://example.test/api');
    SharedPreferences.setMockInitialValues({});
    await AppPreferences().init();
    AlphaAuthSession().clear();
  });
  tearDown(() => AlphaAuthSession().clear());
  test(
      'syncPendingItems does not read the SQLite queue when local queue is disabled',
      () async {
    final dao = _ThrowingSyncQueueDao();
    final service = SyncQueueService(
      syncQueueDao: dao,
      disableLocalQueue: true,
    );

    await service.syncPendingItems();

    expect(dao.wasTouched, isFalse);
  });

  test('guest legacy and foreign queue entries are never dispatched or removed',
      () async {
    final queue = _Queue([
      _item('legacy'),
      _item('guest', owner: null),
      _item('foreign', owner: 'A'),
      _item('mine', owner: 'B'),
    ]);
    final adapter = _Adapter();
    final service = SyncQueueService(
        syncQueueDao: queue, dio: Dio()..httpClientAdapter = adapter);
    await service.syncPendingItems();
    expect(adapter.requests, isEmpty);
    AlphaAuthSession().setUser(userId: 'B');
    await service.syncPendingItems();
    expect(adapter.requests.map((request) => request.data['id']), ['mine']);
    expect(adapter.requests.single.data.containsKey(SyncQueueDao.ownerKey),
        isFalse);
    expect(queue.deleted, ['mine']);
  });

  test(
      'account switch after success acknowledges delivery and stops subsequent requests',
      () async {
    AlphaAuthSession().setUser(userId: 'A');
    final queue = _Queue([_item('one', owner: 'A'), _item('two', owner: 'A')]);
    final adapter =
        _Adapter(onRequest: () => AlphaAuthSession().setUser(userId: 'B'));
    await SyncQueueService(
            syncQueueDao: queue, dio: Dio()..httpClientAdapter = adapter)
        .syncPendingItems();
    expect(adapter.requests.length, 1);
    expect(queue.deleted, ['one']);
    expect(AppPreferences().lastSyncCursor, isNull);
  });

  test(
      'returning account drains remaining work without replaying successful CREATE',
      () async {
    FlutterSecureStorage.setMockInitialValues({});
    final client = ApiClient();
    final previousAdapter = client.dio.httpClientAdapter;
    addTearDown(() async {
      await client.clearToken();
      client.dio.httpClientAdapter = previousAdapter;
    });
    await client.setToken('dummy-A');
    AlphaAuthSession().setUser(userId: 'A');
    final queue = _Queue([
      SyncQueueItem(
          id: 'create-deck-A',
          entityType: 'deck',
          entityId: 'deck-A',
          operation: 'CREATE',
          payload: jsonEncode({'id': 'deck-A', SyncQueueDao.ownerKey: 'A'})),
      SyncQueueItem(
          id: 'create-card-A',
          entityType: 'flashcard',
          entityId: 'card-A',
          operation: 'CREATE',
          payload: jsonEncode({
            'id': 'card-A',
            'deck_id': 'deck-A',
            SyncQueueDao.ownerKey: 'A'
          })),
    ]);
    final adapter = _DuplicateRejectingAdapter(onFirstCreate: () async {
      await client.setToken('dummy-B');
      AlphaAuthSession().setUser(userId: 'B');
    });
    client.dio.httpClientAdapter = adapter;
    final service = SyncQueueService(syncQueueDao: queue, apiClient: client);

    await service.syncPendingItems();

    expect(queue.deleted, ['create-deck-A']);
    expect((await queue.getPendingItems()).map((item) => item.id),
        ['create-card-A']);
    expect(adapter.created, {'/vocab/my-decks:deck-A'});
    expect(adapter.requests.length, 1);
    expect(AppPreferences().lastSyncCursor, isNull);
    await service.syncPendingItems();
    expect(adapter.requests.length, 1);
    expect(queue.deleted, ['create-deck-A']);

    await client.setToken('dummy-A');
    AlphaAuthSession().setUser(userId: 'A');
    await service.syncPendingItems();

    expect(queue.deleted, ['create-deck-A', 'create-card-A']);
    expect(await queue.getPendingItems(), isEmpty);
    expect(adapter.requests.map((request) => request.data['id']),
        ['deck-A', 'card-A']);
    expect(adapter.created,
        {'/vocab/my-decks:deck-A', '/vocab/my-decks/deck-A/cards:card-A'});
    expect(adapter.requests.map((request) => request.headers['Authorization']),
        ['Bearer dummy-A', 'Bearer dummy-A']);
    expect(adapter.requests.map((request) => request.extra['syncOwnerUserId']),
        ['A', 'A']);
    expect(AppPreferences().lastSyncCursor, isNotNull);
  });

  test(
      'failed prerequisite stops queue without advancing successful sync cursor',
      () async {
    AlphaAuthSession().setUser(userId: 'A');
    final queue = _Queue([_item('one', owner: 'A'), _item('two', owner: 'A')]);
    final adapter = _Adapter(status: 503);
    await SyncQueueService(
            syncQueueDao: queue, dio: Dio()..httpClientAdapter = adapter)
        .syncPendingItems();
    expect(adapter.requests.length, 1);
    expect(queue.deleted, isEmpty);
    expect(AppPreferences().lastSyncCursor, isNull);
  });

  for (final type in ['deck', 'flashcard']) {
    test(
        '$type CREATE with lost response reconciles before draining later work',
        () async {
      AlphaAuthSession().setUser(userId: 'A');
      final item = _createItem(type);
      final queue = _Queue([item, _item('later', owner: 'A')]);
      final adapter = _LostResponseAdapter();
      final service = SyncQueueService(
          syncQueueDao: queue, dio: Dio()..httpClientAdapter = adapter);

      await service.syncPendingItems();
      expect(queue.deleted, isEmpty);
      expect(AppPreferences().lastSyncCursor, isNull);
      await service.syncPendingItems();

      expect(queue.deleted, [item.id, 'later']);
      expect(adapter.creates, 2); // One entity plus the subsequent deck.
      expect(adapter.requests.map((r) => r.method),
          ['POST', 'POST', 'GET', 'POST']);
      expect(
          adapter.requests[2].path,
          type == 'deck'
              ? '/vocab/my-decks/deck'
              : '/vocab/my-decks/cards/card');
      expect(adapter.requests.every((r) => r.extra['syncOwnerUserId'] == 'A'),
          isTrue);
      expect(AppPreferences().lastSyncCursor, isNotNull);
    });
  }

  for (final mismatch in [
    {'id': 'other'},
    {'deck_id': 'other'},
    {'back': 'different'},
    {'fsrs_step': 1},
    {'share_image': 1},
    {'notes': 'different'},
    {'last_review_date': '2025-01-02T00:00:00Z'},
  ]) {
    test('conflicting CREATE retains queue when remote differs: $mismatch',
        () async {
      AlphaAuthSession().setUser(userId: 'A');
      final queue =
          _Queue([_createItem('flashcard'), _item('later', owner: 'A')]);
      final adapter = _LostResponseAdapter(remoteChanges: mismatch);
      final service = SyncQueueService(
          syncQueueDao: queue, dio: Dio()..httpClientAdapter = adapter);
      await service.syncPendingItems();
      await service.syncPendingItems();
      expect(queue.deleted, isEmpty);
      expect(adapter.creates, 1);
      expect(AppPreferences().lastSyncCursor, isNull);
    });
  }

  for (final status in [404, 503]) {
    test('failed CREATE reconciliation ($status) retains prerequisite',
        () async {
      AlphaAuthSession().setUser(userId: 'A');
      final queue = _Queue([_createItem('deck'), _item('later', owner: 'A')]);
      final adapter = _LostResponseAdapter(getStatus: status);
      final service = SyncQueueService(
          syncQueueDao: queue, dio: Dio()..httpClientAdapter = adapter);
      await service.syncPendingItems();
      await service.syncPendingItems();
      expect(queue.deleted, isEmpty);
      expect(adapter.creates, 1);
      expect(AppPreferences().lastSyncCursor, isNull);
    });
  }

  test('account change during reconciliation does not acknowledge or continue',
      () async {
    AlphaAuthSession().setUser(userId: 'A');
    final queue = _Queue([_createItem('deck'), _item('later', owner: 'A')]);
    final adapter = _LostResponseAdapter(
        onGet: () => AlphaAuthSession().setUser(userId: 'B'));
    final service = SyncQueueService(
        syncQueueDao: queue, dio: Dio()..httpClientAdapter = adapter);
    await service.syncPendingItems();
    await service.syncPendingItems();
    expect(queue.deleted, isEmpty);
    expect(adapter.creates, 1);
    expect(AppPreferences().lastSyncCursor, isNull);
  });

  test('same-account token replacement invalidates in-flight reconciliation',
      () async {
    FlutterSecureStorage.setMockInitialValues({});
    final client = ApiClient();
    await client.setToken('dummy-A');
    AlphaAuthSession().setUser(userId: 'A');
    addTearDown(client.clearToken);
    Future<void>? rotating;
    final queue = _Queue([_createItem('deck'), _item('later', owner: 'A')]);
    final adapter = _LostResponseAdapter(onGet: () {
      rotating = client.setToken('dummy-new-A');
      AlphaAuthSession().setUser(userId: 'A');
    });
    final service = SyncQueueService(
        syncQueueDao: queue, dio: Dio()..httpClientAdapter = adapter);
    await service.syncPendingItems();
    await service.syncPendingItems();
    await rotating;
    expect(queue.deleted, isEmpty);
    expect(adapter.creates, 1);
    expect(AppPreferences().lastSyncCursor, isNull);
  });

  test('SyncProvider.syncAll never stamps successful cursor after failed drain',
      () async {
    AlphaAuthSession().setUser(userId: 'A');
    final previous = DateTime.utc(2025, 1, 1);
    await AppPreferences().setLastSyncCursor(previous);
    final queue = _Queue([_item('one', owner: 'A')]);
    final adapter = _Adapter(status: 503);
    final provider = SyncProvider(
        syncQueueService: SyncQueueService(
            syncQueueDao: queue, dio: Dio()..httpClientAdapter = adapter));
    await provider.syncAll();
    expect(AppPreferences().lastSyncCursor, previous);
    expect(queue.deleted, isEmpty);
    provider.dispose();
  });

  test('drains >100 items across multiple batches and advances cursor once done',
      () async {
    AlphaAuthSession().setUser(userId: 'A');
    final items = List.generate(235, (i) => _item('deck-$i', owner: 'A'));
    final queue = _Queue(items);
    final adapter = _Adapter(status: 200);
    final service = SyncQueueService(
      syncQueueDao: queue,
      dio: Dio()..httpClientAdapter = adapter,
    );

    final summary = await service.syncPendingItems();

    expect(summary.pushedCount, 235);
    expect(summary.remainingPendingCount, 0);
    expect(summary.quarantinedCount, 0);
    expect(summary.stoppedByTransientError, isFalse);
    expect(queue.deleted.length, 235);
    expect(adapter.requests.length, 235);
    expect(queue.getPendingCalls, greaterThanOrEqualTo(3));
    expect(AppPreferences().lastSyncCursor, isNotNull);
  });

  test('batch safety cap stops cleanly without advancing cursor when items remain',
      () async {
    AlphaAuthSession().setUser(userId: 'A');
    final items = List.generate(25, (i) => _item('deck-$i', owner: 'A'));
    final queue = _Queue(items);
    final adapter = _Adapter(status: 200);
    final service = SyncQueueService(
      syncQueueDao: queue,
      dio: Dio()..httpClientAdapter = adapter,
      batchSize: 10,
      maxBatchesPerDrain: 2,
    );

    final summary = await service.syncPendingItems();

    expect(summary.pushedCount, 20);
    expect(summary.remainingPendingCount, 5);
    expect(summary.stoppedByTransientError, isFalse);
    expect(AppPreferences().lastSyncCursor, isNull);
  });

  test(
      'poison-pill 404/400 item is quarantined, blocks same entity ops, and unrelated entities continue',
      () async {
    AlphaAuthSession().setUser(userId: 'A');
    final queue = _Queue([
      SyncQueueItem(
        id: 'bad-deck-create',
        entityType: 'deck',
        entityId: 'bad-deck',
        operation: 'CREATE',
        payload: jsonEncode({
          'id': 'bad-deck',
          'name': 'Bad Deck',
          SyncQueueDao.ownerKey: 'A',
          SyncQueueDao.retryCountKey: 0,
        }),
      ),
      SyncQueueItem(
        id: 'bad-deck-update',
        entityType: 'deck',
        entityId: 'bad-deck',
        operation: 'UPDATE',
        payload: jsonEncode({
          'id': 'bad-deck',
          'name': 'Bad Deck Updated',
          SyncQueueDao.ownerKey: 'A',
        }),
      ),
      SyncQueueItem(
        id: 'bad-deck-card-create',
        entityType: 'flashcard',
        entityId: 'card-in-bad-deck',
        operation: 'CREATE',
        payload: jsonEncode({
          'id': 'card-in-bad-deck',
          'deck_id': 'bad-deck',
          'front': 'blocked',
          SyncQueueDao.ownerKey: 'A',
        }),
      ),
      _item('good-deck-1', owner: 'A'),
      _item('good-deck-2', owner: 'A'),
    ]);
    final adapter = _ConditionalAdapter((options) {
      if (options.data is Map && options.data['id'] == 'bad-deck') {
        return ResponseBody.fromString(
          jsonEncode({'message': 'Invalid deck payload'}),
          400,
          headers: {
            Headers.contentTypeHeader: ['application/json']
          },
        );
      }
      return ResponseBody.fromString('{}', 200);
    });
    final service = SyncQueueService(
      syncQueueDao: queue,
      dio: Dio()..httpClientAdapter = adapter,
    );

    final summary = await service.syncPendingItems();

    expect(summary.pushedCount, 2);
    expect(summary.quarantinedCount, 1);
    expect(summary.remainingPendingCount, 2); // bad-deck-update + bad-deck-card-create
    expect(summary.stoppedByTransientError, isFalse);
    expect(queue.deleted, ['good-deck-1', 'good-deck-2']);
    expect((await queue.getQuarantinedItems()).map((e) => e.id),
        ['bad-deck-create']);
    // Blocked follow-up ops were NOT dispatched to backend
    expect(
      adapter.requests.map((r) => (r.data as Map)['id']),
      ['bad-deck', 'good-deck-1', 'good-deck-2'],
    );
    // All internal _sync_* metadata keys are stripped from outgoing payloads
    expect(
      adapter.requests.every((r) =>
          !(r.data as Map).keys.any((k) => k.toString().startsWith('_sync_'))),
      isTrue,
    );
    // Cursor must not advance while dependent pending items remain
    expect(AppPreferences().lastSyncCursor, isNull);
  });

  test('transient 500/timeout stops drain without quarantining items', () async {
    AlphaAuthSession().setUser(userId: 'A');
    final queue = _Queue([_item('one', owner: 'A'), _item('two', owner: 'A')]);
    final adapter = _ConditionalAdapter((options) {
      throw DioException(
        requestOptions: options,
        type: DioExceptionType.connectionTimeout,
      );
    });
    final service = SyncQueueService(
      syncQueueDao: queue,
      dio: Dio()..httpClientAdapter = adapter,
    );

    final summary = await service.syncPendingItems();

    expect(summary.pushedCount, 0);
    expect(summary.quarantinedCount, 0);
    expect(summary.remainingPendingCount, 2);
    expect(summary.stoppedByTransientError, isTrue);
    expect(await queue.getQuarantinedItems(), isEmpty);
    expect(adapter.requests.length, 1);
    expect(AppPreferences().lastSyncCursor, isNull);
  });

  test('SyncProvider retries and discards quarantined items cleanly', () async {
    AlphaAuthSession().setUser(userId: 'A');
    var failBadDeck = true;
    final queue = _Queue([
      SyncQueueItem(
        id: 'q-1',
        entityType: 'deck',
        entityId: 'deck-retry',
        operation: 'CREATE',
        payload: jsonEncode({
          'id': 'deck-retry',
          'name': 'Retry Deck',
          SyncQueueDao.ownerKey: 'A',
        }),
      ),
      SyncQueueItem(
        id: 'q-2',
        entityType: 'deck',
        entityId: 'deck-discard',
        operation: 'UPDATE',
        payload: jsonEncode({
          'id': 'deck-discard',
          'name': 'Discard Deck',
          SyncQueueDao.ownerKey: 'A',
        }),
      ),
    ]);
    final adapter = _ConditionalAdapter((options) {
      final id = options.data is Map ? options.data['id'] : null;
      if (id == 'deck-retry' && failBadDeck) {
        return ResponseBody.fromString('{"message":"Not found"}', 404, headers: {
          Headers.contentTypeHeader: ['application/json']
        });
      }
      if (id == 'deck-discard') {
        return ResponseBody.fromString('{"message":"Gone"}', 404, headers: {
          Headers.contentTypeHeader: ['application/json']
        });
      }
      return ResponseBody.fromString('{}', 200);
    });
    final provider = SyncProvider(
      syncQueueService: SyncQueueService(
        syncQueueDao: queue,
        dio: Dio()..httpClientAdapter = adapter,
      ),
    );

    await provider.drainPendingQueue(force: true);
    expect(provider.quarantinedCount, 2);
    expect(provider.pendingQueueCount, 0);

    // Retry q-1 after backend issue is fixed
    failBadDeck = false;
    await provider.retryQuarantinedItem('q-1');
    expect(queue.deleted, ['q-1']);
    expect(provider.quarantinedItems.map((e) => e.id), ['q-2']);

      // Discard q-2 permanently
    await provider.discardQuarantinedItem('q-2');
    expect(provider.quarantinedItems, isEmpty);
    expect(provider.pendingQueueCount, 0);
    expect(provider.lastSyncError, isNull);
    provider.dispose();
  });

  test('discarding the sole quarantined item clears stale lastSyncError',
      () async {
    AlphaAuthSession().setUser(userId: 'A');
    final queue = _Queue([
      SyncQueueItem(
        id: 'only-bad',
        entityType: 'deck',
        entityId: 'deck-bad',
        operation: 'CREATE',
        payload: jsonEncode({
          'id': 'deck-bad',
          'name': 'Bad Deck',
          SyncQueueDao.ownerKey: 'A',
        }),
      ),
    ]);
    final adapter = _ConditionalAdapter((options) {
      return ResponseBody.fromString('{"message":"Invalid deck"}', 400,
          headers: {
            Headers.contentTypeHeader: ['application/json']
          });
    });
    final provider = SyncProvider(
      syncQueueService: SyncQueueService(
        syncQueueDao: queue,
        dio: Dio()..httpClientAdapter = adapter,
      ),
    );

    await provider.drainPendingQueue(force: true);
    expect(provider.quarantinedCount, 1);
    expect(provider.lastSyncError, isNotNull);

    await provider.discardQuarantinedItem('only-bad');
    expect(provider.quarantinedCount, 0);
    expect(provider.pendingQueueCount, 0);
    expect(provider.lastSyncError, isNull);
    provider.dispose();
  });

  test(
      'permanent 404 on flashcard-1 in deck-A does not block sibling flashcard-2, while permanent 400 on deck-A CREATE skips child flashcard CREATE',
      () async {
    AlphaAuthSession().setUser(userId: 'A');

    // (1) Permanent 404 on flashcard-1 in deck-A must quarantine flashcard-1,
    // skip a later op on flashcard-1, and STILL sync sibling flashcard-2 in deck-A.
    final siblingQueue = _Queue([
      SyncQueueItem(
        id: 'card-1-update',
        entityType: 'flashcard',
        entityId: 'flashcard-1',
        operation: 'UPDATE',
        payload: jsonEncode({
          'id': 'flashcard-1',
          'deck_id': 'deck-A',
          'front': 'deleted remotely',
          SyncQueueDao.ownerKey: 'A',
        }),
      ),
      SyncQueueItem(
        id: 'card-1-delete',
        entityType: 'flashcard',
        entityId: 'flashcard-1',
        operation: 'DELETE',
        payload: jsonEncode({
          'id': 'flashcard-1',
          'deck_id': 'deck-A',
          SyncQueueDao.ownerKey: 'A',
        }),
      ),
      SyncQueueItem(
        id: 'card-2-update',
        entityType: 'flashcard',
        entityId: 'flashcard-2',
        operation: 'UPDATE',
        payload: jsonEncode({
          'id': 'flashcard-2',
          'deck_id': 'deck-A',
          'front': 'healthy sibling',
          SyncQueueDao.ownerKey: 'A',
        }),
      ),
    ]);
    final siblingAdapter = _ConditionalAdapter((options) {
      if (options.path.contains('flashcard-1')) {
        return ResponseBody.fromString('{"message":"Card not found"}', 404,
            headers: {
              Headers.contentTypeHeader: ['application/json']
            });
      }
      return ResponseBody.fromString('{}', 200);
    });
    final siblingSummary = await SyncQueueService(
      syncQueueDao: siblingQueue,
      dio: Dio()..httpClientAdapter = siblingAdapter,
    ).syncPendingItems();

    expect(siblingSummary.pushedCount, 1);
    expect(siblingSummary.quarantinedCount, 1);
    expect(siblingSummary.remainingPendingCount, 1); // card-1-delete skipped
    expect(siblingSummary.stoppedByTransientError, isFalse);
    expect(siblingQueue.deleted, ['card-2-update']);
    expect((await siblingQueue.getQuarantinedItems()).map((e) => e.id),
        ['card-1-update']);
    expect(
      siblingAdapter.requests.map((r) => r.path),
      [
        '/vocab/my-decks/deck-A/cards/flashcard-1',
        '/vocab/my-decks/deck-A/cards/flashcard-2',
      ],
    );

    // (2) Permanent 400 on deck-A CREATE must quarantine deck-A CREATE and
    // skip a subsequent flashcard CREATE in deck-A.
    final parentQueue = _Queue([
      SyncQueueItem(
        id: 'deck-a-create',
        entityType: 'deck',
        entityId: 'deck-A',
        operation: 'CREATE',
        payload: jsonEncode({
          'id': 'deck-A',
          'name': 'Invalid Deck A',
          SyncQueueDao.ownerKey: 'A',
        }),
      ),
      SyncQueueItem(
        id: 'card-in-deck-a-create',
        entityType: 'flashcard',
        entityId: 'flashcard-child',
        operation: 'CREATE',
        payload: jsonEncode({
          'id': 'flashcard-child',
          'deck_id': 'deck-A',
          'front': 'child card',
          SyncQueueDao.ownerKey: 'A',
        }),
      ),
      _item('unrelated-deck', owner: 'A'),
    ]);
    final parentAdapter = _ConditionalAdapter((options) {
      if (options.data is Map && options.data['id'] == 'deck-A') {
        return ResponseBody.fromString('{"message":"Invalid deck"}', 400,
            headers: {
              Headers.contentTypeHeader: ['application/json']
            });
      }
      return ResponseBody.fromString('{}', 200);
    });
    final parentSummary = await SyncQueueService(
      syncQueueDao: parentQueue,
      dio: Dio()..httpClientAdapter = parentAdapter,
    ).syncPendingItems();

    expect(parentSummary.pushedCount, 1);
    expect(parentSummary.quarantinedCount, 1);
    expect(parentSummary.remainingPendingCount, 1); // card-in-deck-a-create skipped
    expect(parentSummary.stoppedByTransientError, isFalse);
    expect(parentQueue.deleted, ['unrelated-deck']);
    expect((await parentQueue.getQuarantinedItems()).map((e) => e.id),
        ['deck-a-create']);
    expect(
      parentAdapter.requests.map((r) => (r.data as Map)['id']),
      ['deck-A', 'unrelated-deck'],
    );
  });

  test('second drain seeds blockedEntityIds from persisted quarantined items so child flashcards stay pending',
      () async {
    AlphaAuthSession().setUser(userId: 'A');
    final queue = _Queue([
      SyncQueueItem(
        id: 'deck-a-create',
        entityType: 'deck',
        entityId: 'deck-A',
        operation: 'CREATE',
        payload: jsonEncode({
          'id': 'deck-A',
          'name': 'Invalid Deck A',
          SyncQueueDao.ownerKey: 'A',
        }),
      ),
      SyncQueueItem(
        id: 'card-in-deck-a-create',
        entityType: 'flashcard',
        entityId: 'flashcard-child',
        operation: 'CREATE',
        payload: jsonEncode({
          'id': 'flashcard-child',
          'deck_id': 'deck-A',
          'front': 'child card',
          SyncQueueDao.ownerKey: 'A',
        }),
      ),
    ]);
    final adapter = _ConditionalAdapter((options) {
      if (options.data is Map && options.data['id'] == 'deck-A') {
        return ResponseBody.fromString('{"message":"Invalid deck"}', 400,
            headers: {
              Headers.contentTypeHeader: ['application/json']
            });
      }
      return ResponseBody.fromString('{"message":"Deck not found"}', 404,
          headers: {
            Headers.contentTypeHeader: ['application/json']
          });
    });
    final service = SyncQueueService(
      syncQueueDao: queue,
      dio: Dio()..httpClientAdapter = adapter,
    );

    final drain1 = await service.syncPendingItems();
    expect(drain1.quarantinedCount, 1);
    expect(drain1.remainingPendingCount, 1);

    // Second drain must NOT dispatch or quarantine card-in-deck-a-create
    final drain2 = await service.syncPendingItems();
    expect(drain2.quarantinedCount, 0);
    expect(drain2.remainingPendingCount, 1);
    expect((await queue.getQuarantinedItems()).map((e) => e.id),
        ['deck-a-create']);
    expect(adapter.requests.length, 1);
  });

  test('multi-batch drain skips >= batchSize blocked children and still syncs healthy deck behind them',
      () async {
    AlphaAuthSession().setUser(userId: 'A');
    final queue = _Queue([
      SyncQueueItem(
        id: 'deck-a-create',
        entityType: 'deck',
        entityId: 'deck-A',
        operation: 'CREATE',
        payload: jsonEncode({
          'id': 'deck-A',
          'name': 'Bad Deck',
          SyncQueueDao.ownerKey: 'A',
        }),
      ),
      for (var i = 1; i <= 6; i++)
        SyncQueueItem(
          id: 'child-$i',
          entityType: 'flashcard',
          entityId: 'card-$i',
          operation: 'CREATE',
          payload: jsonEncode({
            'id': 'card-$i',
            'deck_id': 'deck-A',
            'front': 'word $i',
            SyncQueueDao.ownerKey: 'A',
          }),
        ),
      _item('healthy-deck-after', owner: 'A'),
    ]);
    final adapter = _ConditionalAdapter((options) {
      if (options.data is Map && options.data['id'] == 'deck-A') {
        return ResponseBody.fromString('{"message":"Invalid deck"}', 400,
            headers: {
              Headers.contentTypeHeader: ['application/json']
            });
      }
      return ResponseBody.fromString('{}', 200);
    });
    final service = SyncQueueService(
      syncQueueDao: queue,
      dio: Dio()..httpClientAdapter = adapter,
      batchSize: 5,
      maxBatchesPerDrain: 10,
    );

    final summary = await service.syncPendingItems();

    expect(summary.quarantinedCount, 1);
    expect(summary.pushedCount, 1);
    expect(summary.remainingPendingCount, 6);
    expect(queue.deleted, ['healthy-deck-after']);
    expect(
      adapter.requests.map((r) => (r.data as Map)['id']),
      ['deck-A', 'healthy-deck-after'],
    );
  });

  test('CREATE 409 reconciliation succeeds for flashcard even when older backend omits source_card_id',
      () async {
    AlphaAuthSession().setUser(userId: 'A');
    final queue = _Queue([_createItem('flashcard')]);
    final adapter = _LostResponseAdapter(omitKeys: const {'source_card_id'});
    final service = SyncQueueService(
      syncQueueDao: queue,
      dio: Dio()..httpClientAdapter = adapter,
    );

    final first = await service.syncPendingItems();
    expect(first.stoppedByTransientError, isTrue);

    final second = await service.syncPendingItems();
    expect(second.pushedCount, 1);
    expect(second.stoppedByTransientError, isFalse);
    expect(queue.deleted, ['create-flashcard']);
  });
}

SyncQueueItem _item(String id, {String? owner}) => SyncQueueItem(
    id: id,
    entityType: 'deck',
    entityId: id,
    operation: 'CREATE',
    payload: jsonEncode(
        {'id': id, if (id != 'legacy') SyncQueueDao.ownerKey: owner}));

SyncQueueItem _createItem(String type) => SyncQueueItem(
    id: 'create-$type',
    entityType: type,
    entityId: type == 'deck' ? 'deck' : 'card',
    operation: 'CREATE',
    payload: jsonEncode({
      ...(type == 'deck'
          ? Deck(
                  id: 'deck',
                  name: ' Deck ',
                  sourceLanguage: 'en',
                  tags: [' alpha ', 'beta'],
                  autoPlayTtsOnFlip: false)
              .toMap()
          : Flashcard(
                  id: 'card',
                  deckId: 'deck',
                  front: 'word',
                  back: 'meaning',
                  shareImage: false,
                  notes: '',
                  tags: [' alpha ', 'beta'],
                  fsrsState: 2,
                  fsrsStep: null,
                  lastReviewDate: DateTime.parse('2025-01-01T07:00:00+07:00'))
              .toMap()),
      SyncQueueDao.ownerKey: 'A',
    }));

/// Stores POST before losing its response, like a server-side committed timeout.
class _LostResponseAdapter implements HttpClientAdapter {
  final Map<String, dynamic> remoteChanges;
  final Set<String> omitKeys;
  final int getStatus;
  final void Function()? onGet;
  final requests = <RequestOptions>[];
  Map<String, dynamic>? stored;
  int creates = 0;
  _LostResponseAdapter(
      {this.remoteChanges = const {},
      this.omitKeys = const {},
      this.getStatus = 200,
      this.onGet});
  @override
  Future<ResponseBody> fetch(RequestOptions options, Stream<Uint8List>? stream,
      Future<void>? cancel) async {
    requests.add(options);
    if (options.method == 'GET') {
      onGet?.call();
      final payload = <String, dynamic>{
        ...stored!,
        ...remoteChanges,
      };
      for (final key in omitKeys) {
        payload.remove(key);
      }
      return ResponseBody.fromString(
          jsonEncode({
            'success': true,
            'data': payload,
          }),
          getStatus,
          headers: {
            Headers.contentTypeHeader: ['application/json']
          });
    }
    final body = Map<String, dynamic>.from(options.data as Map);
    if (stored != null &&
        body['id'] == stored!['id'].toString().toLowerCase()) {
      return ResponseBody.fromString('{}', 409);
    }
    creates++;
    if (stored == null) {
      stored = {
        ...body,
        if (body.containsKey('name')) 'name': body['name'].toString().trim(),
        'tags':
            body['tags'].toString().split(',').map((t) => t.trim()).join(','),
        if (body['notes'] == '') 'notes': null,
        'id': body.containsKey('deck_id')
            ? body['id']
            : body['id'].toString().toUpperCase(),
        if (body.containsKey('deck_id'))
          'deck_id': body['deck_id'].toString().toUpperCase(),
        // Backend assigns timestamps and serializes dates in UTC milliseconds.
        'created_at': '2026-10-23T00:00:00.000Z',
        'updated_at': '2026-10-23T00:00:00.000Z',
        if (body.containsKey('last_review_date'))
          'last_review_date': '2025-01-01T00:00:00.000Z',
        if (body.containsKey('share_image'))
          'share_image': body['share_image'] == false ? 0 : 1,
        if (body.containsKey('auto_play_tts_on_flip'))
          'auto_play_tts_on_flip':
              body['auto_play_tts_on_flip'] == false ? 0 : 1,
      };
      throw DioException(
          requestOptions: options, type: DioExceptionType.receiveTimeout);
    }
    return ResponseBody.fromString('{}', 200);
  }

  @override
  void close({bool force = false}) {}
}

class _Queue extends SyncQueueDao {
  final List<SyncQueueItem> items;
  final deleted = <String>[];
  int getPendingCalls = 0;
  _Queue(this.items);

  @override
  Future<List<SyncQueueItem>> getPendingItems({
    int limit = 100,
    Set<String>? excludeIds,
  }) async {
    getPendingCalls++;
    return items
        .where((item) =>
            !deleted.contains(item.id) &&
            !SyncQueueDao.isQuarantined(item) &&
            (excludeIds == null || !excludeIds.contains(item.id)))
        .take(limit)
        .toList();
  }

  @override
  Future<List<SyncQueueItem>> getQuarantinedItems() async {
    final owner = AlphaAuthSession().userId;
    if (owner == null || owner.isEmpty) return [];
    return items.where((item) {
      if (deleted.contains(item.id)) return false;
      final payload = SyncQueueDao.decodePayload(item.payload);
      return payload[SyncQueueDao.ownerKey] == owner &&
          payload[SyncQueueDao.quarantinedKey] == true;
    }).toList();
  }

  @override
  Future<int> getPendingCount() async {
    final owner = AlphaAuthSession().userId;
    if (owner == null || owner.isEmpty) return 0;
    return items.where((item) {
      if (deleted.contains(item.id)) return false;
      final payload = SyncQueueDao.decodePayload(item.payload);
      return payload[SyncQueueDao.ownerKey] == owner &&
          payload[SyncQueueDao.quarantinedKey] != true;
    }).length;
  }

  @override
  Future<void> markQuarantined(String id, String errorMessage) async {
    final idx = items.indexWhere((item) => item.id == id);
    if (idx < 0) return;
    final current = items[idx];
    final data = SyncQueueDao.decodePayload(current.payload);
    data[SyncQueueDao.quarantinedKey] = true;
    data[SyncQueueDao.errorKey] = errorMessage;
    data[SyncQueueDao.failedAtKey] = DateTime.now().toIso8601String();
    data[SyncQueueDao.retryCountKey] =
        ((data[SyncQueueDao.retryCountKey] as num?)?.toInt() ?? 0) + 1;
    items[idx] = SyncQueueItem(
      id: current.id,
      entityType: current.entityType,
      entityId: current.entityId,
      operation: current.operation,
      payload: jsonEncode(data),
      createdAt: current.createdAt,
    );
  }

  @override
  Future<void> retryQuarantinedItem(String id) async {
    final idx = items.indexWhere((item) => item.id == id);
    if (idx < 0) return;
    final current = items[idx];
    final data = SyncQueueDao.decodePayload(current.payload);
    data.remove(SyncQueueDao.quarantinedKey);
    data.remove(SyncQueueDao.errorKey);
    data.remove(SyncQueueDao.failedAtKey);
    items[idx] = SyncQueueItem(
      id: current.id,
      entityType: current.entityType,
      entityId: current.entityId,
      operation: current.operation,
      payload: jsonEncode(data),
      createdAt: current.createdAt,
    );
  }

  @override
  Future<int> discardQuarantinedItem(String id) => delete(id);

  @override
  Future<int> delete(String id) async {
    deleted.add(id);
    return 1;
  }
}

class _ConditionalAdapter implements HttpClientAdapter {
  final ResponseBody Function(RequestOptions options) handler;
  final requests = <RequestOptions>[];
  _ConditionalAdapter(this.handler);

  @override
  Future<ResponseBody> fetch(RequestOptions options, Stream<Uint8List>? stream,
      Future<void>? cancel) async {
    requests.add(options);
    return handler(options);
  }

  @override
  void close({bool force = false}) {}
}

class _Adapter implements HttpClientAdapter {
  final void Function()? onRequest;
  final int status;
  final requests = <RequestOptions>[];
  _Adapter({this.onRequest, this.status = 200});
  @override
  Future<ResponseBody> fetch(RequestOptions options, Stream<Uint8List>? stream,
      Future<void>? cancel) async {
    requests.add(options);
    onRequest?.call();
    return ResponseBody.fromString('{}', status);
  }

  @override
  void close({bool force = false}) {}
}

class _DuplicateRejectingAdapter implements HttpClientAdapter {
  final Future<void> Function() onFirstCreate;
  final created = <String>{};
  final requests = <RequestOptions>[];
  _DuplicateRejectingAdapter({required this.onFirstCreate});

  @override
  Future<ResponseBody> fetch(RequestOptions options, Stream<Uint8List>? stream,
      Future<void>? cancel) async {
    requests.add(options);
    final key = '${options.path}:${options.data['id']}';
    if (!created.add(key)) return ResponseBody.fromString('{}', 409);
    if (created.length == 1) await onFirstCreate();
    return ResponseBody.fromString('{}', 200);
  }

  @override
  void close({bool force = false}) {}
}

class _ThrowingSyncQueueDao extends SyncQueueDao {
  bool wasTouched = false;

  @override
  Future<List<SyncQueueItem>> getPendingItems({
    int limit = 100,
    Set<String>? excludeIds,
  }) async {
    wasTouched = true;
    throw StateError('SQLite queue should not be read');
  }
}
