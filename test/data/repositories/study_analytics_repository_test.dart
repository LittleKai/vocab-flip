import 'package:flutter_test/flutter_test.dart';
import 'package:sqflite_common_ffi/sqflite_ffi.dart';
import 'package:vocabflip/core/constants/app_constants.dart';
import 'package:vocabflip/data/local/database/study_analytics_dao.dart';
import 'package:vocabflip/data/models/flashcard.dart';
import 'package:vocabflip/data/models/study_session.dart';
import 'package:vocabflip/data/repositories/study_analytics_repository.dart';

void main() {
  group('DailyStudyActivity', () {
    test('calculates accuracy from studied and correct cards', () {
      final activity = DailyStudyActivity(
        day: DateTime(2026, 5, 29),
        cardsStudied: 10,
        cardsCorrect: 7,
        cardsIncorrect: 3,
        totalTimeSeconds: 120,
      );

      expect(activity.accuracy, 70);
    });

    test('returns zero accuracy when no cards were studied', () {
      final activity = DailyStudyActivity(
        day: DateTime(2026, 5, 29),
        cardsStudied: 0,
        cardsCorrect: 0,
        cardsIncorrect: 0,
        totalTimeSeconds: 0,
      );

      expect(activity.accuracy, 0);
    });
  });

  group('ReviewForecast.fromFlashcards', () {
    final fixedNow = DateTime(2026, 12, 18, 15, 30);
    final today = DateTime(2026, 12, 18);

    test('buckets overdue, today, future days, unscheduled, and out-of-window exactly once', () {
      final cards = [
        // Unscheduled new card
        Flashcard(
          id: 'new-1',
          deckId: 'deck-a',
          front: 'new1',
          back: 'm1',
          repetitions: 0,
          nextReviewDate: null,
        ),
        // Overdue: 1 millisecond before local midnight
        Flashcard(
          id: 'overdue-edge',
          deckId: 'deck-a',
          front: 'overdue',
          back: 'm2',
          repetitions: 2,
          nextReviewDate: DateTime(2026, 12, 17, 23, 59, 59, 999),
        ),
        // Overdue: 5 days ago
        Flashcard(
          id: 'overdue-old',
          deckId: 'deck-b',
          front: 'old',
          back: 'm3',
          repetitions: 3,
          nextReviewDate: DateTime(2026, 12, 13, 10, 0),
        ),
        // Today exact start boundary (00:00:00.000) -> today bucket, NOT overdue
        Flashcard(
          id: 'today-midnight',
          deckId: 'deck-a',
          front: 'today0',
          back: 'm4',
          repetitions: 1,
          nextReviewDate: DateTime(2026, 12, 18, 0, 0, 0),
        ),
        // Earlier today (before fixedNow, after midnight) -> today bucket, NOT overdue
        Flashcard(
          id: 'today-morning',
          deckId: 'deck-a',
          front: 'today1',
          back: 'm5',
          repetitions: 1,
          nextReviewDate: DateTime(2026, 12, 18, 8, 0),
        ),
        // Day +2
        Flashcard(
          id: 'day2',
          deckId: 'deck-a',
          front: 'day2',
          back: 'm6',
          repetitions: 2,
          nextReviewDate: DateTime(2026, 12, 20, 21, 0),
        ),
        // Last day of 7-day window (day +6 at 23:59:59)
        Flashcard(
          id: 'day6-edge',
          deckId: 'deck-b',
          front: 'day6',
          back: 'm7',
          repetitions: 4,
          nextReviewDate: DateTime(2026, 12, 24, 23, 59, 59),
        ),
        // Exactly day +7 at 00:00:00 -> outside 7-day window
        Flashcard(
          id: 'day7-outside',
          deckId: 'deck-a',
          front: 'day7',
          back: 'm8',
          repetitions: 5,
          nextReviewDate: DateTime(2026, 12, 25, 0, 0, 0),
        ),
      ];

      final forecast = ReviewForecast.fromFlashcards(
        cards,
        days: 7,
        now: fixedNow,
      );

      expect(forecast.unscheduledCount, 1);
      expect(forecast.overdueCount, 2);
      expect(forecast.dailyCounts.length, 7);
      expect(forecast.dailyCounts[today], 2);
      expect(forecast.dailyCounts[DateTime(2026, 12, 19)], 0);
      expect(forecast.dailyCounts[DateTime(2026, 12, 20)], 1);
      expect(forecast.dailyCounts[DateTime(2026, 12, 21)], 0);
      expect(forecast.dailyCounts[DateTime(2026, 12, 22)], 0);
      expect(forecast.dailyCounts[DateTime(2026, 12, 23)], 0);
      expect(forecast.dailyCounts[DateTime(2026, 12, 24)], 1);

      // Single-count invariant: 7 cards in scope (8 total minus 1 beyond window)
      final totalCounted = forecast.unscheduledCount +
          forecast.overdueCount +
          forecast.totalUpcoming;
      expect(totalCounted, 7);
    });

    test('supports per-deck filtering', () {
      final cards = [
        Flashcard(
          id: 'a1',
          deckId: 'deck-a',
          front: 'a1',
          back: 'm1',
          repetitions: 0,
          nextReviewDate: null,
        ),
        Flashcard(
          id: 'a2',
          deckId: 'deck-a',
          front: 'a2',
          back: 'm2',
          repetitions: 1,
          nextReviewDate: DateTime(2026, 12, 19, 12, 0),
        ),
        Flashcard(
          id: 'b1',
          deckId: 'deck-b',
          front: 'b1',
          back: 'm3',
          repetitions: 2,
          nextReviewDate: DateTime(2026, 12, 17, 12, 0),
        ),
      ];

      final deckA = ReviewForecast.fromFlashcards(
        cards,
        days: 7,
        now: fixedNow,
        deckId: 'deck-a',
      );

      expect(deckA.unscheduledCount, 1);
      expect(deckA.overdueCount, 0);
      expect(deckA.dailyCounts[DateTime(2026, 12, 19)], 1);
      expect(deckA.totalUpcoming, 1);
    });
  });

  group('StudyAnalyticsRepository.getUpcomingReviewForecast (SQLite)', () {
    late Database db;
    late StudyAnalyticsRepository repository;

    setUp(() async {
      sqfliteFfiInit();
      db = await databaseFactoryFfi.openDatabase(inMemoryDatabasePath);
      await db.execute('''
        CREATE TABLE ${AppConstants.tableFlashcards} (
          id TEXT PRIMARY KEY,
          deck_id TEXT NOT NULL,
          next_review_date TEXT,
          repetitions INTEGER NOT NULL DEFAULT 0
        )
      ''');
      repository = StudyAnalyticsRepository(
        dao: StudyAnalyticsDao(database: db),
      );
    });

    tearDown(() async {
      await db.close();
    });

    test('queries SQLite with fixed-clock day boundaries and per-deck filter', () async {
      final fixedNow = DateTime(2026, 12, 18, 22, 15);
      final rows = [
        {'id': 'c1', 'deck_id': 'd1', 'next_review_date': null, 'repetitions': 0},
        {'id': 'c2', 'deck_id': 'd1', 'next_review_date': DateTime(2026, 12, 17, 23, 59).toIso8601String(), 'repetitions': 1},
        {'id': 'c3', 'deck_id': 'd1', 'next_review_date': DateTime(2026, 12, 18, 0, 0).toIso8601String(), 'repetitions': 2},
        {'id': 'c4', 'deck_id': 'd1', 'next_review_date': DateTime(2026, 12, 21, 9, 0).toIso8601String(), 'repetitions': 3},
        {'id': 'c5', 'deck_id': 'd1', 'next_review_date': DateTime(2026, 12, 25, 0, 0).toIso8601String(), 'repetitions': 4},
        {'id': 'c6', 'deck_id': 'd2', 'next_review_date': DateTime(2026, 12, 18, 12, 0).toIso8601String(), 'repetitions': 1},
        {'id': 'c7', 'deck_id': 'd2', 'next_review_date': null, 'repetitions': 0},
      ];
      for (final row in rows) {
        await db.insert(AppConstants.tableFlashcards, row);
      }

      final allForecast = await repository.getUpcomingReviewForecast(
        days: 7,
        now: fixedNow,
      );
      expect(allForecast.unscheduledCount, 2);
      expect(allForecast.overdueCount, 1);
      expect(allForecast.dailyCounts[DateTime(2026, 12, 18)], 2);
      expect(allForecast.dailyCounts[DateTime(2026, 12, 21)], 1);
      expect(allForecast.totalUpcoming, 3);
      expect(
        allForecast.unscheduledCount +
            allForecast.overdueCount +
            allForecast.totalUpcoming,
        6, // 7 inserted minus c5 beyond day +6
      );

      final deck1Forecast = await repository.getUpcomingReviewForecast(
        days: 7,
        deckId: 'd1',
        now: fixedNow,
      );
      expect(deck1Forecast.unscheduledCount, 1);
      expect(deck1Forecast.overdueCount, 1);
      expect(deck1Forecast.dailyCounts[DateTime(2026, 12, 18)], 1);
      expect(deck1Forecast.dailyCounts[DateTime(2026, 12, 21)], 1);
      expect(deck1Forecast.totalUpcoming, 2);
      expect(
        deck1Forecast.unscheduledCount +
            deck1Forecast.overdueCount +
            deck1Forecast.totalUpcoming,
        4,
      );
    });

    test('getWeeklyActivity buckets UTC timestamps into local calendar day',
        () async {
      final localEnd = DateTime(2026, 12, 18, 22, 0);
      final localStartOfDay = DateTime(2026, 12, 18, 0, 30);
      final sessionAsUtc = StudySession(
        id: 'utc-edge-session',
        deckId: 'd1',
        startedAt: localStartOfDay.toUtc(),
        endedAt: localStartOfDay.add(const Duration(minutes: 10)).toUtc(),
        cardsStudied: 9,
        cardsCorrect: 8,
        cardsIncorrect: 1,
      );
      final fakeDao = _FakeSessionDao([sessionAsUtc]);
      final repo = StudyAnalyticsRepository(dao: fakeDao);

      final weekly = await repo.getWeeklyActivity(now: localEnd);
      final dec18 = weekly.firstWhere(
        (d) => d.day == DateTime(2026, 12, 18),
      );
      expect(dec18.cardsStudied, 9);
      expect(dec18.cardsCorrect, 8);
    });
  });
}

class _FakeSessionDao extends StudyAnalyticsDao {
  final List<StudySession> sessions;
  _FakeSessionDao(this.sessions);

  @override
  Future<List<StudySession>> getSessionsSince(DateTime start) async => sessions;
}
