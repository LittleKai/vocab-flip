import 'package:dio/dio.dart';

import '../../api/api_client.dart';
import '../../auth/alpha_auth_session.dart';
import '../../models/review_log.dart';
import '../../models/study_session.dart';
import 'vocab_api_helpers.dart';

class MongoStudyAnalyticsService {
  final Dio? _dioOverride;
  final AlphaAuthSession _authSession;
  final int Function()? _sessionVersionProvider;

  MongoStudyAnalyticsService({
    Dio? dio,
    AlphaAuthSession? authSession,
    int Function()? sessionVersionProvider,
  })  : _dioOverride = dio,
        _authSession = authSession ?? AlphaAuthSession(),
        _sessionVersionProvider = sessionVersionProvider;

  Dio get _dio => _dioOverride ?? ApiClient().dio;

  int get _sessionVersion =>
      _sessionVersionProvider?.call() ??
      (_dioOverride == null ? ApiClient().sessionVersion : 0);

  ({String userId, int sessionVersion})? _captureSession() {
    if (!_authSession.isAuthenticated) return null;
    final userId = _authSession.userId;
    if (userId == null || userId.isEmpty) return null;
    return (userId: userId, sessionVersion: _sessionVersion);
  }

  bool _isSessionValid(({String userId, int sessionVersion}) snapshot) {
    return _authSession.isAuthenticated &&
        _authSession.userId == snapshot.userId &&
        _sessionVersion == snapshot.sessionVersion;
  }

  Options _requestOptions(({String userId, int sessionVersion}) snapshot) {
    return Options(extra: {
      'syncOwnerUserId': snapshot.userId,
      'sessionVersion': snapshot.sessionVersion,
    });
  }

  Map<String, dynamic> _sessionPayload(StudySession session) {
    return {
      'id': session.id,
      'deck_id': session.deckId,
      'started_at': session.startedAt.toUtc().toIso8601String(),
      'ended_at': session.endedAt?.toUtc().toIso8601String(),
      'cards_studied': session.cardsStudied,
      'cards_correct': session.cardsCorrect,
      'cards_incorrect': session.cardsIncorrect,
      'total_time_seconds': session.totalTimeSeconds,
    };
  }

  Map<String, dynamic> _reviewLogPayload(ReviewLog log) {
    return {
      'id': log.id,
      'flashcard_id': log.flashcardId,
      'session_id': log.sessionId,
      'reviewed_at': log.reviewedAt.toUtc().toIso8601String(),
      'quality': log.quality,
      'response_time_ms': log.responseTimeMs,
      'easiness_factor_before': log.easinessFactorBefore,
      'easiness_factor_after': log.easinessFactorAfter,
      'interval_before': log.intervalBefore,
      'interval_after': log.intervalAfter,
      'rating': log.rating,
      'elapsed_days': log.elapsedDays,
      'state_before': log.stateBefore,
    };
  }

  Future<void> insertSession(StudySession session) async {
    final auth = _captureSession();
    if (auth == null) return;

    try {
      await _dio.post(
        '/vocab/study-sessions',
        data: _sessionPayload(session),
        options: _requestOptions(auth),
      );
    } catch (e) {
      logVocabApiError('insertSession', e);
    }
  }

  Future<void> updateSession(StudySession session) async {
    final auth = _captureSession();
    if (auth == null) return;

    try {
      final sessionId = Uri.encodeComponent(session.id);
      await _dio.put(
        '/vocab/study-sessions/$sessionId',
        data: {
          'ended_at': session.endedAt?.toUtc().toIso8601String(),
          'cards_studied': session.cardsStudied,
          'cards_correct': session.cardsCorrect,
          'cards_incorrect': session.cardsIncorrect,
          'total_time_seconds': session.totalTimeSeconds,
        },
        options: _requestOptions(auth),
      );
    } on DioException catch (e) {
      if (e.response?.statusCode == 404 && _isSessionValid(auth)) {
        try {
          await _dio.post(
            '/vocab/study-sessions',
            data: _sessionPayload(session),
            options: _requestOptions(auth),
          );
          return;
        } catch (fallbackError) {
          logVocabApiError('updateSession.fallbackPost', fallbackError);
          return;
        }
      }
      logVocabApiError('updateSession', e);
    } catch (e) {
      logVocabApiError('updateSession', e);
    }
  }

  Future<void> insertReviewLog(ReviewLog log) async {
    final auth = _captureSession();
    if (auth == null) return;

    try {
      await _dio.post(
        '/vocab/review-logs',
        data: _reviewLogPayload(log),
        options: _requestOptions(auth),
      );
    } catch (e) {
      logVocabApiError('insertReviewLog', e);
    }
  }

  Future<List<StudySession>> getSessionsSince(DateTime start) async {
    final auth = _captureSession();
    if (auth == null) return const [];

    try {
      final response = await _dio.get(
        '/vocab/study-sessions',
        queryParameters: {'since': start.toUtc().toIso8601String()},
        options: _requestOptions(auth),
      );
      if (!_isSessionValid(auth)) return const [];

      final docs = unwrapApiList(response.data);
      return docs.map(StudySession.fromMap).toList();
    } catch (e) {
      logVocabApiError('getSessionsSince', e);
      return const [];
    }
  }

  Future<List<ReviewLog>> getReviewLogsSince(DateTime start) async {
    final auth = _captureSession();
    if (auth == null) return const [];

    try {
      final response = await _dio.get(
        '/vocab/review-logs',
        queryParameters: {'since': start.toUtc().toIso8601String()},
        options: _requestOptions(auth),
      );
      if (!_isSessionValid(auth)) return const [];

      final docs = unwrapApiList(response.data);
      return docs.map(_parseReviewLog).toList();
    } catch (e) {
      logVocabApiError('getReviewLogsSince', e);
      return const [];
    }
  }

  Future<Map<DateTime, int>> getHeatmapData(DateTime startDate) async {
    final auth = _captureSession();
    if (auth == null) return const {};

    try {
      final response = await _dio.get(
        '/vocab/analytics/heatmap',
        queryParameters: {
          'since': startDate.toUtc().toIso8601String(),
          'tz_offset_minutes': DateTime.now().timeZoneOffset.inMinutes,
        },
        options: _requestOptions(auth),
      );
      if (!_isSessionValid(auth)) return const {};

      final data = unwrapApiMap(response.data);
      if (data == null || data.isEmpty) return const {};

      final heatmap = <DateTime, int>{};
      for (final entry in data.entries) {
        final parsedDate = DateTime.tryParse(entry.key);
        if (parsedDate == null) continue;
        final count = (entry.value as num?)?.toInt();
        if (count == null) continue;
        heatmap[DateTime(parsedDate.year, parsedDate.month, parsedDate.day)] =
            count;
      }
      return heatmap;
    } catch (e) {
      logVocabApiError('getHeatmapData', e);
      return const {};
    }
  }

  ReviewLog _parseReviewLog(Map<String, dynamic> doc) {
    final normalized = Map<String, dynamic>.from(doc);
    normalized['easiness_factor_before'] ??= 2.5;
    normalized['easiness_factor_after'] ??= 2.5;
    return ReviewLog.fromMap(normalized);
  }
}
