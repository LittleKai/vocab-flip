import 'package:flutter/foundation.dart';
import 'package:sqflite/sqflite.dart';

import '../../core/utils/spaced_repetition.dart';
import '../auth/alpha_auth_session.dart';
import '../local/database/flashcard_dao.dart';
import '../local/database/study_analytics_dao.dart';
import '../models/flashcard.dart';
import '../models/review_log.dart';
import '../models/study_session.dart';

class DailyStudyActivity {
  final DateTime day;
  final int cardsStudied;
  final int cardsCorrect;
  final int cardsIncorrect;
  final int totalTimeSeconds;

  const DailyStudyActivity({
    required this.day,
    required this.cardsStudied,
    required this.cardsCorrect,
    required this.cardsIncorrect,
    required this.totalTimeSeconds,
  });

  double get accuracy {
    if (cardsStudied == 0) return 0;
    return (cardsCorrect / cardsStudied) * 100;
  }
}

class ReviewForecast {
  final int overdueCount;
  final int unscheduledCount;
  final Map<DateTime, int> dailyCounts;

  const ReviewForecast({
    required this.overdueCount,
    required this.unscheduledCount,
    required this.dailyCounts,
  });

  int get totalUpcoming =>
      dailyCounts.values.fold(0, (sum, count) => sum + count);

  factory ReviewForecast.empty({int days = 7, DateTime? now}) {
    final safeDays = days < 0 ? 0 : days;
    final reference = (now ?? DateTime.now()).toLocal();
    final startOfToday =
        DateTime(reference.year, reference.month, reference.day);
    final counts = <DateTime, int>{
      for (var offset = 0; offset < safeDays; offset++)
        DateTime(startOfToday.year, startOfToday.month,
            startOfToday.day + offset): 0,
    };
    return ReviewForecast(
      overdueCount: 0,
      unscheduledCount: 0,
      dailyCounts: Map<DateTime, int>.unmodifiable(counts),
    );
  }

  factory ReviewForecast.fromFlashcards(
    List<Flashcard> cards, {
    int days = 7,
    DateTime? now,
    String? deckId,
  }) {
    final filtered = deckId == null
        ? cards
        : cards.where((card) => card.deckId == deckId);
    return _buildFromScheduleEntries(
      filtered.map(
        (card) => (
          nextReviewDate: card.nextReviewDate,
          repetitions: card.repetitions,
        ),
      ),
      days: days,
      now: now,
    );
  }

  static ReviewForecast _buildFromScheduleEntries(
    Iterable<({DateTime? nextReviewDate, int repetitions})> entries, {
    required int days,
    DateTime? now,
  }) {
    final safeDays = days < 0 ? 0 : days;
    final reference = (now ?? DateTime.now()).toLocal();
    final startOfToday =
        DateTime(reference.year, reference.month, reference.day);
    final windowEnd = DateTime(
      startOfToday.year,
      startOfToday.month,
      startOfToday.day + safeDays,
    );

    final dailyCounts = <DateTime, int>{
      for (var offset = 0; offset < safeDays; offset++)
        DateTime(startOfToday.year, startOfToday.month,
            startOfToday.day + offset): 0,
    };

    var overdueCount = 0;
    var unscheduledCount = 0;

    for (final entry in entries) {
      final nextReview = entry.nextReviewDate;
      if (nextReview == null) {
        if (entry.repetitions == 0) {
          unscheduledCount++;
        } else {
          overdueCount++;
        }
        continue;
      }

      final localDue = nextReview.toLocal();
      if (localDue.isBefore(startOfToday)) {
        overdueCount++;
      } else if (localDue.isBefore(windowEnd)) {
        final bucketDay = DateTime(localDue.year, localDue.month, localDue.day);
        dailyCounts[bucketDay] = (dailyCounts[bucketDay] ?? 0) + 1;
      }
    }

    return ReviewForecast(
      overdueCount: overdueCount,
      unscheduledCount: unscheduledCount,
      dailyCounts: Map<DateTime, int>.unmodifiable(dailyCounts),
    );
  }
}

class StudyAnalyticsRepository {
  final StudyAnalyticsDao _dao;
  final FlashcardDao? _flashcardDao;

  StudyAnalyticsRepository({
    StudyAnalyticsDao? dao,
    FlashcardDao? flashcardDao,
  })  : _dao = dao ?? StudyAnalyticsDao(),
        _flashcardDao = flashcardDao;

  Future<void> startSession(StudySession session) {
    return _dao.insertSession(session);
  }

  Future<void> completeSession(StudySession session) {
    return _dao.updateSession(session);
  }

  Future<void> logReview({
    required Flashcard before,
    required Flashcard after,
    required ReviewRating rating,
    required String sessionId,
    required int responseTimeMs,
    DateTime? reviewedAt,
    DatabaseExecutor? executor,
  }) {
    final effectiveReviewedAt = reviewedAt ?? DateTime.now();
    final rawElapsedDays = before.lastReviewDate == null
        ? 0
        : effectiveReviewedAt.difference(before.lastReviewDate!).inDays;
    final elapsedDays = rawElapsedDays < 0 ? 0 : rawElapsedDays;

    return _dao.insertReviewLog(
      ReviewLog(
        flashcardId: before.id,
        sessionId: sessionId,
        reviewedAt: effectiveReviewedAt,
        quality: SM2Scheduler.buttonToQuality(rating),
        responseTimeMs: responseTimeMs,
        easinessFactorBefore: before.easinessFactor,
        easinessFactorAfter: after.easinessFactor,
        intervalBefore: before.interval,
        intervalAfter: after.interval,
        rating: _ratingToInt(rating),
        elapsedDays: elapsedDays,
        stateBefore: before.fsrsState,
      ),
      executor: executor,
    );
  }

  static int _ratingToInt(ReviewRating rating) {
    switch (rating) {
      case ReviewRating.again:
        return 1;
      case ReviewRating.hard:
        return 2;
      case ReviewRating.good:
        return 3;
      case ReviewRating.easy:
        return 4;
    }
  }

  Future<List<DailyStudyActivity>> getWeeklyActivity({DateTime? now}) async {
    final end = _dateOnly(now ?? DateTime.now());
    final start = DateTime(end.year, end.month, end.day - 6);
    final sessions = await _dao.getSessionsSince(start);
    final byDay = {
      for (var offset = 0; offset < 7; offset++)
        DateTime(start.year, start.month, start.day + offset): <StudySession>[],
    };

    for (final session in sessions) {
      final day = _dateOnly(session.startedAt);
      if (byDay.containsKey(day)) {
        byDay[day]!.add(session);
      }
    }

    return byDay.entries.map((entry) {
      final daySessions = entry.value;
      return DailyStudyActivity(
        day: entry.key,
        cardsStudied:
            daySessions.fold(0, (sum, item) => sum + item.cardsStudied),
        cardsCorrect:
            daySessions.fold(0, (sum, item) => sum + item.cardsCorrect),
        cardsIncorrect:
            daySessions.fold(0, (sum, item) => sum + item.cardsIncorrect),
        totalTimeSeconds:
            daySessions.fold(0, (sum, item) => sum + item.totalTimeSeconds),
      );
    }).toList();
  }

  Future<ReviewForecast> getUpcomingReviewForecast({
    int days = 7,
    String? deckId,
    DateTime? now,
  }) async {
    if (kIsWeb) {
      if (!AlphaAuthSession().isAuthenticated) {
        return ReviewForecast.empty(days: days, now: now);
      }
      final flashcardDao = _flashcardDao ?? FlashcardDao();
      final cards = deckId != null
          ? await flashcardDao.getByDeckId(deckId)
          : await flashcardDao.getAll();
      return ReviewForecast.fromFlashcards(
        cards,
        days: days,
        now: now,
        deckId: deckId,
      );
    }

    final rows = await _dao.getFlashcardReviewSchedules(deckId: deckId);
    final entries = rows.map((row) {
      final rawDate = row['next_review_date'] as String?;
      return (
        nextReviewDate: rawDate != null ? DateTime.tryParse(rawDate) : null,
        repetitions: (row['repetitions'] as num?)?.toInt() ?? 0,
      );
    });
    return ReviewForecast._buildFromScheduleEntries(
      entries,
      days: days,
      now: now,
    );
  }

  static DateTime _dateOnly(DateTime value) {
    final local = value.toLocal();
    return DateTime(local.year, local.month, local.day);
  }
}
