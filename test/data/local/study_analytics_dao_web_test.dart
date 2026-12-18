import 'package:flutter_test/flutter_test.dart';
import 'package:sqflite/sqflite.dart';
import 'package:vocabflip/data/local/database/app_database.dart';
import 'package:vocabflip/data/local/database/study_analytics_dao.dart';
import 'package:vocabflip/data/models/review_log.dart';
import 'package:vocabflip/data/models/study_session.dart';
import 'package:vocabflip/data/remote/mongo/mongo_study_analytics_service.dart';

void main() {
  group('StudyAnalyticsDao Web routing', () {
    late _FakeMongoStudyAnalyticsService fakeRemote;
    late _ThrowingAppDatabase throwingDb;
    late StudyAnalyticsDao dao;

    final session = StudySession(
      id: 'session-web-1',
      deckId: 'deck-web-1',
      startedAt: DateTime.utc(2026, 12, 18, 9, 0),
      endedAt: DateTime.utc(2026, 12, 18, 9, 10),
      cardsStudied: 15,
      cardsCorrect: 13,
      cardsIncorrect: 2,
      totalTimeSeconds: 600,
    );

    final reviewLog = ReviewLog(
      id: 'log-web-1',
      flashcardId: 'card-web-1',
      sessionId: 'session-web-1',
      reviewedAt: DateTime.utc(2026, 12, 18, 9, 5),
      quality: 4,
      responseTimeMs: 1400,
      easinessFactorBefore: 2.5,
      easinessFactorAfter: 2.6,
      intervalBefore: 1,
      intervalAfter: 6,
    );

    final since = DateTime.utc(2026, 12, 11);
    final heatmapResult = {
      DateTime(2026, 12, 18): 15,
    };

    setUp(() {
      fakeRemote = _FakeMongoStudyAnalyticsService(
        sessionsToReturn: [session],
        reviewLogsToReturn: [reviewLog],
        heatmapToReturn: heatmapResult,
      );
      throwingDb = _ThrowingAppDatabase();
      dao = StudyAnalyticsDao(
        appDatabase: throwingDb,
        remoteService: fakeRemote,
        isWebOverride: true,
      );
    });

    test('routes all 6 analytics methods to remoteService without touching SQLite',
        () async {
      await dao.insertSession(session);
      await dao.updateSession(session);
      await dao.insertReviewLog(reviewLog);
      final sessions = await dao.getSessionsSince(since);
      final logs = await dao.getReviewLogsSince(since);
      final heatmap = await dao.getHeatmapData(since);

      expect(fakeRemote.insertedSessions, [session]);
      expect(fakeRemote.updatedSessions, [session]);
      expect(fakeRemote.insertedLogs, [reviewLog]);
      expect(fakeRemote.sessionsSinceCalls, [since]);
      expect(fakeRemote.reviewLogsSinceCalls, [since]);
      expect(fakeRemote.heatmapSinceCalls, [since]);

      expect(sessions, [session]);
      expect(logs, [reviewLog]);
      expect(heatmap, heatmapResult);
      expect(throwingDb.databaseAccessCount, 0);
    });

    test('getFlashcardReviewSchedules stays empty on Web without touching SQLite',
        () async {
      final schedules =
          await dao.getFlashcardReviewSchedules(deckId: 'deck-web-1');

      expect(schedules, isEmpty);
      expect(throwingDb.databaseAccessCount, 0);
    });
  });
}

class _ThrowingAppDatabase implements AppDatabase {
  int databaseAccessCount = 0;

  @override
  Future<Database> get database async {
    databaseAccessCount++;
    throw StateError('SQLite must not be accessed on Web');
  }

  @override
  dynamic noSuchMethod(Invocation invocation) {
    throw StateError('Unexpected AppDatabase call on Web: ${invocation.memberName}');
  }
}

class _FakeMongoStudyAnalyticsService extends MongoStudyAnalyticsService {
  final List<StudySession> sessionsToReturn;
  final List<ReviewLog> reviewLogsToReturn;
  final Map<DateTime, int> heatmapToReturn;

  final insertedSessions = <StudySession>[];
  final updatedSessions = <StudySession>[];
  final insertedLogs = <ReviewLog>[];
  final sessionsSinceCalls = <DateTime>[];
  final reviewLogsSinceCalls = <DateTime>[];
  final heatmapSinceCalls = <DateTime>[];

  _FakeMongoStudyAnalyticsService({
    required this.sessionsToReturn,
    required this.reviewLogsToReturn,
    required this.heatmapToReturn,
  });

  @override
  Future<void> insertSession(StudySession session) async {
    insertedSessions.add(session);
  }

  @override
  Future<void> updateSession(StudySession session) async {
    updatedSessions.add(session);
  }

  @override
  Future<void> insertReviewLog(ReviewLog log) async {
    insertedLogs.add(log);
  }

  @override
  Future<List<StudySession>> getSessionsSince(DateTime start) async {
    sessionsSinceCalls.add(start);
    return sessionsToReturn;
  }

  @override
  Future<List<ReviewLog>> getReviewLogsSince(DateTime start) async {
    reviewLogsSinceCalls.add(start);
    return reviewLogsToReturn;
  }

  @override
  Future<Map<DateTime, int>> getHeatmapData(DateTime startDate) async {
    heatmapSinceCalls.add(startDate);
    return heatmapToReturn;
  }
}
