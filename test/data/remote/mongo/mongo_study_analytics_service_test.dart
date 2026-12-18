import 'dart:async';
import 'dart:convert';
import 'dart:typed_data';

import 'package:dio/dio.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:vocabflip/data/auth/alpha_auth_session.dart';
import 'package:vocabflip/data/models/review_log.dart';
import 'package:vocabflip/data/models/study_session.dart';
import 'package:vocabflip/data/remote/mongo/mongo_study_analytics_service.dart';

void main() {
  final startedAt = DateTime.utc(2026, 12, 18, 10, 0, 0);
  final endedAt = DateTime.utc(2026, 12, 18, 10, 15, 0);
  final reviewedAt = DateTime.utc(2026, 12, 18, 10, 5, 0);
  final since = DateTime.utc(2026, 12, 11, 0, 0, 0);

  StudySession makeSession() => StudySession(
        id: 'session-1',
        deckId: 'deck-1',
        startedAt: startedAt,
        endedAt: endedAt,
        cardsStudied: 12,
        cardsCorrect: 10,
        cardsIncorrect: 2,
        totalTimeSeconds: 900,
      );

  ReviewLog makeReviewLog() => ReviewLog(
        id: 'log-1',
        flashcardId: 'card-1',
        sessionId: 'session-1',
        reviewedAt: reviewedAt,
        quality: 4,
        responseTimeMs: 1850,
        easinessFactorBefore: 2.5,
        easinessFactorAfter: 2.6,
        intervalBefore: 1,
        intervalAfter: 6,
      );

  setUp(() {
    AlphaAuthSession().setUser(
      userId: 'user-1',
      email: 'user1@example.test',
      displayName: 'User One',
    );
  });

  tearDown(() {
    AlphaAuthSession().clear();
  });

  group('MongoStudyAnalyticsService authenticated endpoints', () {
    test('insertSession sends POST /vocab/study-sessions with session.toMap()',
        () async {
      final adapter = _RecordingAdapter(
        handler: (options) => _jsonResponse({
          'success': true,
          'data': options.data,
        }),
      );
      final service = _createService(adapter);
      final session = makeSession();

      await service.insertSession(session);

      expect(adapter.requests, hasLength(1));
      final req = adapter.requests.single;
      expect(req.method, 'POST');
      expect(req.path, '/vocab/study-sessions');
      expect(req.data, equals(session.toMap()));
      expect(req.extra['syncOwnerUserId'], 'user-1');
    });

    test('updateSession sends PUT /vocab/study-sessions/:sessionId', () async {
      final adapter = _RecordingAdapter(
        handler: (options) => _jsonResponse({
          'success': true,
          'data': options.data,
        }),
      );
      final service = _createService(adapter);
      final session = makeSession();

      await service.updateSession(session);

      expect(adapter.requests, hasLength(1));
      final req = adapter.requests.single;
      expect(req.method, 'PUT');
      expect(req.path, '/vocab/study-sessions/session-1');
      expect(req.data, {
        'ended_at': endedAt.toIso8601String(),
        'cards_studied': 12,
        'cards_correct': 10,
        'cards_incorrect': 2,
        'total_time_seconds': 900,
      });
    });

    test('insertReviewLog sends POST /vocab/review-logs with log.toMap()',
        () async {
      final adapter = _RecordingAdapter(
        handler: (options) => _jsonResponse({
          'success': true,
          'data': options.data,
        }),
      );
      final service = _createService(adapter);
      final log = makeReviewLog();

      await service.insertReviewLog(log);

      expect(adapter.requests, hasLength(1));
      final req = adapter.requests.single;
      expect(req.method, 'POST');
      expect(req.path, '/vocab/review-logs');
      expect(req.data, equals(log.toMap()));
    });

    test('getSessionsSince sends since query param and unwraps response list',
        () async {
      final expected = makeSession();
      final adapter = _RecordingAdapter(
        handler: (_) => _jsonResponse({
          'success': true,
          'data': [expected.toMap()],
        }),
      );
      final service = _createService(adapter);

      final sessions = await service.getSessionsSince(since);

      expect(adapter.requests, hasLength(1));
      final req = adapter.requests.single;
      expect(req.method, 'GET');
      expect(req.path, '/vocab/study-sessions');
      expect(req.queryParameters, {'since': since.toIso8601String()});

      expect(sessions, hasLength(1));
      expect(sessions.single.id, expected.id);
      expect(sessions.single.deckId, expected.deckId);
      expect(sessions.single.cardsStudied, 12);
      expect(sessions.single.cardsCorrect, 10);
      expect(sessions.single.cardsIncorrect, 2);
      expect(sessions.single.totalTimeSeconds, 900);
    });

    test('getReviewLogsSince sends since query param and unwraps ReviewLogs',
        () async {
      final expected = makeReviewLog();
      final minimalDoc = {
        'id': 'log-2',
        'flashcard_id': 'card-2',
        'session_id': 'session-1',
        'reviewed_at': reviewedAt.toIso8601String(),
        'quality': 3,
        'response_time_ms': 1200,
        'interval_before': 0,
        'interval_after': 1,
      };
      final adapter = _RecordingAdapter(
        handler: (_) => _jsonResponse({
          'success': true,
          'data': [expected.toMap(), minimalDoc],
        }),
      );
      final service = _createService(adapter);

      final logs = await service.getReviewLogsSince(since);

      expect(adapter.requests, hasLength(1));
      final req = adapter.requests.single;
      expect(req.method, 'GET');
      expect(req.path, '/vocab/review-logs');
      expect(req.queryParameters, {'since': since.toIso8601String()});

      expect(logs, hasLength(2));
      expect(logs[0].id, expected.id);
      expect(logs[0].flashcardId, expected.flashcardId);
      expect(logs[0].quality, 4);
      expect(logs[0].easinessFactorAfter, 2.6);
      expect(logs[1].id, 'log-2');
      expect(logs[1].easinessFactorBefore, 2.5);
      expect(logs[1].easinessFactorAfter, 2.5);
    });

    test('getHeatmapData sends since query param and maps YYYY-MM-DD counts',
        () async {
      final adapter = _RecordingAdapter(
        handler: (_) => _jsonResponse({
          'success': true,
          'data': {
            '2026-12-17': 8,
            '2026-12-18': 24,
            'not-a-date': 99,
          },
        }),
      );
      final service = _createService(adapter);

      final heatmap = await service.getHeatmapData(since);

      expect(adapter.requests, hasLength(1));
      final req = adapter.requests.single;
      expect(req.method, 'GET');
      expect(req.path, '/vocab/analytics/heatmap');
      expect(req.queryParameters, {
        'since': since.toUtc().toIso8601String(),
        'tz_offset_minutes': DateTime.now().timeZoneOffset.inMinutes,
      });

      expect(heatmap, {
        DateTime(2026, 12, 17): 8,
        DateTime(2026, 12, 18): 24,
      });
    });
  });

  group('MongoStudyAnalyticsService unauthenticated guards', () {
    setUp(() {
      AlphaAuthSession().clear();
    });

    test('all writes no-op and all reads return empty without HTTP calls',
        () async {
      final adapter = _RecordingAdapter(
        handler: (_) => _jsonResponse({'success': true, 'data': []}),
      );
      final service = _createService(adapter);

      await service.insertSession(makeSession());
      await service.updateSession(makeSession());
      await service.insertReviewLog(makeReviewLog());
      final sessions = await service.getSessionsSince(since);
      final logs = await service.getReviewLogsSince(since);
      final heatmap = await service.getHeatmapData(since);

      expect(adapter.requests, isEmpty);
      expect(sessions, isEmpty);
      expect(logs, isEmpty);
      expect(heatmap, isEmpty);
    });
  });

  group('MongoStudyAnalyticsService stale-read account-switch guards', () {
    test('discards getSessionsSince response if user switches during request',
        () async {
      final completer = Completer<ResponseBody>();
      final adapter = _AsyncAdapter((_) => completer.future);
      final service = _createService(adapter);

      final future = service.getSessionsSince(since);
      AlphaAuthSession().setUser(userId: 'user-2', email: 'user2@example.test');
      completer.complete(_jsonResponse({
        'success': true,
        'data': [makeSession().toMap()],
      }));

      expect(await future, isEmpty);
    });

    test('discards getReviewLogsSince response if user signs out during request',
        () async {
      final completer = Completer<ResponseBody>();
      final adapter = _AsyncAdapter((_) => completer.future);
      final service = _createService(adapter);

      final future = service.getReviewLogsSince(since);
      AlphaAuthSession().clear();
      completer.complete(_jsonResponse({
        'success': true,
        'data': [makeReviewLog().toMap()],
      }));

      expect(await future, isEmpty);
    });

    test('discards getHeatmapData response if sessionVersion changes in flight',
        () async {
      var sessionVersion = 1;
      final completer = Completer<ResponseBody>();
      final adapter = _AsyncAdapter((_) => completer.future);
      final dio = Dio(BaseOptions(baseUrl: 'https://example.test/api'))
        ..httpClientAdapter = adapter;
      final service = MongoStudyAnalyticsService(
        dio: dio,
        sessionVersionProvider: () => sessionVersion,
      );

      final future = service.getHeatmapData(since);
      sessionVersion = 2;
      completer.complete(_jsonResponse({
        'success': true,
        'data': {'2026-12-18': 15},
      }));

      expect(await future, isEmpty);
    });
  });

  group('MongoStudyAnalyticsService 404 and network graceful fallback', () {
    test('returns empty and does not throw on 404 responses', () async {
      final adapter = _RecordingAdapter(
        handler: (_) => _jsonResponse(
          {'success': false, 'message': 'Not found'},
          statusCode: 404,
        ),
      );
      final service = _createService(adapter);

      await expectLater(service.insertSession(makeSession()), completes);
      await expectLater(service.updateSession(makeSession()), completes);
      await expectLater(service.insertReviewLog(makeReviewLog()), completes);
      expect(await service.getSessionsSince(since), isEmpty);
      expect(await service.getReviewLogsSince(since), isEmpty);
      expect(await service.getHeatmapData(since), isEmpty);
    });

    test('returns empty and does not throw on network connection error',
        () async {
      final adapter = _AsyncAdapter(
        (options) => Future<ResponseBody>.error(
          DioException(
            requestOptions: options,
            type: DioExceptionType.connectionError,
            message: 'Offline',
          ),
        ),
      );
      final service = _createService(adapter);

      await expectLater(service.insertSession(makeSession()), completes);
      await expectLater(service.updateSession(makeSession()), completes);
      await expectLater(service.insertReviewLog(makeReviewLog()), completes);
      expect(await service.getSessionsSince(since), isEmpty);
      expect(await service.getReviewLogsSince(since), isEmpty);
      expect(await service.getHeatmapData(since), isEmpty);
    });

    test('serializes local DateTimes as UTC (trailing Z) and sends tz_offset_minutes for heatmap',
        () async {
      final adapter = _RecordingAdapter(
        handler: (options) {
          if (options.path.contains('/heatmap')) {
            return _jsonResponse({'success': true, 'data': {'2026-12-18': 5}});
          }
          if (options.method == 'GET') {
            return _jsonResponse({'success': true, 'data': []});
          }
          return _jsonResponse({'success': true, 'data': {}});
        },
      );
      final service = _createService(adapter);

      final localStart = DateTime(2026, 12, 18, 1, 30);
      final localEnd = DateTime(2026, 12, 18, 1, 45);
      final localSession = StudySession(
        id: 'sess-local',
        deckId: 'deck-local',
        startedAt: localStart,
        endedAt: localEnd,
        cardsStudied: 5,
      );
      final localLog = ReviewLog(
        id: 'log-local',
        flashcardId: 'card-local',
        sessionId: 'sess-local',
        reviewedAt: localStart,
        quality: 4,
        easinessFactorBefore: 2.5,
        easinessFactorAfter: 2.6,
        intervalBefore: 1,
        intervalAfter: 6,
      );

      await service.insertSession(localSession);
      await service.updateSession(localSession);
      await service.insertReviewLog(localLog);
      await service.getSessionsSince(localStart);
      await service.getReviewLogsSince(localStart);
      await service.getHeatmapData(localStart);

      expect(adapter.requests.length, 6);
      final postSession = adapter.requests[0].data as Map<String, dynamic>;
      expect((postSession['started_at'] as String).endsWith('Z'), isTrue);
      expect((postSession['ended_at'] as String).endsWith('Z'), isTrue);

      final putSession = adapter.requests[1].data as Map<String, dynamic>;
      expect((putSession['ended_at'] as String).endsWith('Z'), isTrue);

      final postLog = adapter.requests[2].data as Map<String, dynamic>;
      expect((postLog['reviewed_at'] as String).endsWith('Z'), isTrue);

      expect(
        (adapter.requests[3].queryParameters['since'] as String).endsWith('Z'),
        isTrue,
      );
      expect(
        (adapter.requests[4].queryParameters['since'] as String).endsWith('Z'),
        isTrue,
      );
      expect(
        (adapter.requests[5].queryParameters['since'] as String).endsWith('Z'),
        isTrue,
      );
      expect(
        adapter.requests[5].queryParameters['tz_offset_minutes'],
        DateTime.now().timeZoneOffset.inMinutes,
      );
    });

    test('updateSession falls back to POST upsert when PUT returns 404',
        () async {
      final adapter = _RecordingAdapter(
        handler: (options) {
          if (options.method == 'PUT') {
            return _jsonResponse(
              {'success': false, 'message': 'Study session not found'},
              statusCode: 404,
            );
          }
          return _jsonResponse({'success': true, 'data': {'id': 'sess-1'}});
        },
      );
      final service = _createService(adapter);

      await service.updateSession(makeSession());

      expect(adapter.requests.length, 2);
      expect(adapter.requests[0].method, 'PUT');
      expect(adapter.requests[0].path, '/vocab/study-sessions/session-1');
      expect(adapter.requests[1].method, 'POST');
      expect(adapter.requests[1].path, '/vocab/study-sessions');
      final fallbackBody = adapter.requests[1].data as Map<String, dynamic>;
      expect(fallbackBody['id'], 'session-1');
      expect(fallbackBody['deck_id'], 'deck-1');
      expect(fallbackBody['cards_studied'], 12);
    });
  });
}

MongoStudyAnalyticsService _createService(HttpClientAdapter adapter) {
  final dio = Dio(BaseOptions(baseUrl: 'https://example.test/api'))
    ..httpClientAdapter = adapter;
  return MongoStudyAnalyticsService(dio: dio);
}

ResponseBody _jsonResponse(
  Map<String, dynamic> body, {
  int statusCode = 200,
}) {
  return ResponseBody.fromString(
    jsonEncode(body),
    statusCode,
    headers: {
      Headers.contentTypeHeader: ['application/json'],
    },
  );
}

class _RecordingAdapter implements HttpClientAdapter {
  final ResponseBody Function(RequestOptions options) handler;
  final requests = <RequestOptions>[];

  _RecordingAdapter({required this.handler});

  @override
  Future<ResponseBody> fetch(
    RequestOptions options,
    Stream<Uint8List>? requestStream,
    Future<void>? cancelFuture,
  ) async {
    requests.add(options);
    return handler(options);
  }

  @override
  void close({bool force = false}) {}
}

class _AsyncAdapter implements HttpClientAdapter {
  final Future<ResponseBody> Function(RequestOptions options) handler;

  _AsyncAdapter(this.handler);

  @override
  Future<ResponseBody> fetch(
    RequestOptions options,
    Stream<Uint8List>? requestStream,
    Future<void>? cancelFuture,
  ) {
    return handler(options);
  }

  @override
  void close({bool force = false}) {}
}
