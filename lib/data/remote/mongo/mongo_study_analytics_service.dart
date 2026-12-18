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

  Future<void> insertSession(StudySession session) async {
    final auth = _captureSession();
    if (auth == null) return;

    try {
      await _dio.post(
        '/vocab/study-sessions',
        data: session.toMap(),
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
          'ended_at': session.endedAt?.toIso8601String(),
          'cards_studied': session.cardsStudied,
          'cards_correct': session.cardsCorrect,
          'cards_incorrect': session.cardsIncorrect,
          'total_time_seconds': session.totalTimeSeconds,
        },
        options: _requestOptions(auth),
      );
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
        data: log.toMap(),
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
        queryParameters: {'since': start.toIso8601String()},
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
        queryParameters: {'since': start.toIso8601String()},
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
        queryParameters: {'since': startDate.toIso8601String()},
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
