import 'dart:convert';

import 'package:flutter_test/flutter_test.dart';
import 'package:shared_preferences/shared_preferences.dart';
import 'package:sqflite_common_ffi/sqflite_ffi.dart';
import 'package:vocabflip/core/utils/fsrs_scheduler.dart';
import 'package:vocabflip/core/utils/spaced_repetition.dart';
import 'package:vocabflip/data/local/database/study_analytics_dao.dart';
import 'package:vocabflip/data/local/preferences/app_preferences.dart';
import 'package:vocabflip/data/models/card_srs_state.dart';
import 'package:vocabflip/data/models/flashcard.dart';
import 'package:vocabflip/data/models/review_log.dart';
import 'package:vocabflip/data/repositories/study_analytics_repository.dart';
import 'package:vocabflip/presentation/providers/settings_provider.dart';

void main() {
  final now = DateTime.utc(2026, 10, 23, 12);

  test('review state survives copy, SQLite/API map and backup JSON', () {
    final result =
        FSRSScheduler().review(const CardSrsState(), ReviewRating.good, now);
    final card =
        Flashcard(deckId: 'deck', front: 'one', back: 'mot', notes: 'note')
            .copyWith(
      repetitions: result.repetitions,
      stability: result.stability,
      difficulty: result.difficulty,
      fsrsState: result.fsrsState,
      fsrsStep: result.fsrsStep,
      nextReviewDate: result.nextReviewDate,
      lastReviewDate: now,
    );
    for (final restored in [
      card,
      Flashcard.fromMap(jsonDecode(jsonEncode(card.toMap()))),
      Flashcard.fromJson(jsonDecode(jsonEncode(card.toJson())), 'deck'),
    ]) {
      expect(restored.fsrsState, result.fsrsState);
      expect(restored.fsrsStep, 1);
      expect(restored.stability, result.stability);
      expect(restored.difficulty, result.difficulty);
      expect(restored.nextReviewDate, result.nextReviewDate);
      expect(restored.repetitions, result.repetitions);
      expect(restored.notes, 'note');
      expect(restored.lastReviewDate, now);
    }
  });

  test('learning step one graduates on Good', () {
    final result = FSRSScheduler().review(
        CardSrsState(
          fsrsState: 0,
          fsrsStep: 1,
          stability: 3.2,
          difficulty: 5,
          lastReviewDate: now.subtract(const Duration(minutes: 10)),
        ),
        ReviewRating.good,
        now);
    expect(result.fsrsState, 1);
    expect(result.fsrsStep, isNull);
    final learning = Flashcard(
        deckId: 'deck', front: 'one', back: 'mot', fsrsState: 0, fsrsStep: 1);
    expect(learning.copyWith(front: 'two').fsrsStep, 1);
    final graduated = learning.copyWith(
        fsrsState: result.fsrsState, fsrsStep: result.fsrsStep);
    expect(graduated.fsrsStep, isNull);
    expect(Flashcard.fromMap(graduated.toMap()).fsrsStep, isNull);
    expect(Flashcard.fromJson(graduated.toJson(), 'deck').fsrsStep, isNull);
    expect(learning.srsState.copyWith(fsrsStep: null).fsrsStep, isNull);
  });

  test(
      'relearning resumes stored step and missing legacy step defaults to zero',
      () {
    for (final step in [0, null]) {
      final result = FSRSScheduler().review(
          CardSrsState(
            fsrsState: 2,
            fsrsStep: step,
            stability: 3.2,
            difficulty: 5,
            lastReviewDate: now.subtract(const Duration(minutes: 10)),
          ),
          ReviewRating.hard,
          now);
      expect(result.fsrsState, 2);
      expect(result.fsrsStep, 0);
    }
  });

  test('old backup without notes or last review remains readable', () {
    final card = Flashcard.fromJson({'front': 'one', 'back': 'mot'}, 'deck');
    expect(card.notes, isNull);
    expect(card.lastReviewDate, isNull);
    expect(card.fsrsState, isNull);
    expect(card.sourceCardId, isNull);
  });

  test('sourceCardId and ReviewLog telemetry survive serialization round-trip',
      () {
    final card = Flashcard(
      deckId: 'deck',
      sourceCardId: 'pub-123',
      front: 'bank',
      back: 'ngân hàng',
    );
    expect(card.copyWith(back: 'bờ sông').sourceCardId, 'pub-123');
    expect(
      Flashcard.fromMap(jsonDecode(jsonEncode(card.toMap()))).sourceCardId,
      'pub-123',
    );
    expect(
      Flashcard.fromJson(jsonDecode(jsonEncode(card.toJson())), 'deck')
          .sourceCardId,
      'pub-123',
    );

    final log = ReviewLog(
      flashcardId: card.id,
      sessionId: 'sess-1',
      reviewedAt: now,
      quality: 4,
      easinessFactorBefore: 2.5,
      easinessFactorAfter: 2.5,
      intervalBefore: 5,
      intervalAfter: 12,
      rating: 3,
      elapsedDays: 5,
      stateBefore: 1,
    );
    final restoredLog = ReviewLog.fromMap(log.toMap());
    expect(restoredLog.rating, 3);
    expect(restoredLog.elapsedDays, 5);
    expect(restoredLog.stateBefore, 1);

    final copiedLog = log.copyWith(rating: 4, elapsedDays: 7, stateBefore: 2);
    expect(copiedLog.rating, 4);
    expect(copiedLog.elapsedDays, 7);
    expect(copiedLog.stateBefore, 2);
  });

  test(
      'desiredRetention 0.80 schedules longer or equal intervals than 0.95 on the same review card',
      () {
    final matureReviewState = CardSrsState(
      repetitions: 3,
      interval: 10,
      stability: 10.0,
      difficulty: 5.0,
      fsrsState: 1, // State.review
      fsrsStep: null,
      lastReviewDate: now.subtract(const Duration(days: 10)),
      nextReviewDate: now,
    );

    final lowRetention = FSRSScheduler(desiredRetention: 0.80);
    final defaultRetention = FSRSScheduler();
    final highRetention = FSRSScheduler(desiredRetention: 0.95);

    expect(defaultRetention.desiredRetention, 0.90);

    final lowResult =
        lowRetention.review(matureReviewState, ReviewRating.good, now);
    final defaultResult =
        defaultRetention.review(matureReviewState, ReviewRating.good, now);
    final highResult =
        highRetention.review(matureReviewState, ReviewRating.good, now);

    expect(lowResult.interval, greaterThanOrEqualTo(defaultResult.interval));
    expect(defaultResult.interval, greaterThanOrEqualTo(highResult.interval));
    expect(lowResult.interval, greaterThan(highResult.interval));

    final lowPreviews =
        lowRetention.getIntervalPreviews(matureReviewState, now);
    final highPreviews =
        highRetention.getIntervalPreviews(matureReviewState, now);
    expect(
      lowPreviews[ReviewRating.good]!,
      greaterThanOrEqualTo(highPreviews[ReviewRating.good]!),
    );
  });

  test('desiredRetention clamps out-of-range values to [0.80, 0.95]', () {
    final reviewState = CardSrsState(
      repetitions: 3,
      interval: 10,
      stability: 10.0,
      difficulty: 5.0,
      fsrsState: 1,
      fsrsStep: null,
      lastReviewDate: now.subtract(const Duration(days: 10)),
      nextReviewDate: now,
    );

    final tooLow = FSRSScheduler(desiredRetention: 0.50);
    final minBound =
        FSRSScheduler(desiredRetention: FSRSScheduler.minDesiredRetention);
    final tooHigh = FSRSScheduler(desiredRetention: 0.99);
    final maxBound =
        FSRSScheduler(desiredRetention: FSRSScheduler.maxDesiredRetention);
    final nanRetention = FSRSScheduler(desiredRetention: double.nan);

    expect(tooLow.desiredRetention, FSRSScheduler.minDesiredRetention);
    expect(tooHigh.desiredRetention, FSRSScheduler.maxDesiredRetention);
    expect(nanRetention.desiredRetention, FSRSScheduler.defaultDesiredRetention);

    final tooLowResult = tooLow.review(reviewState, ReviewRating.good, now);
    final minBoundResult = minBound.review(reviewState, ReviewRating.good, now);
    final tooHighResult = tooHigh.review(reviewState, ReviewRating.good, now);
    final maxBoundResult = maxBound.review(reviewState, ReviewRating.good, now);

    expect(tooLowResult.stability, minBoundResult.stability);
    expect(tooLowResult.difficulty, minBoundResult.difficulty);
    expect(tooHighResult.stability, maxBoundResult.stability);
    expect(tooHighResult.difficulty, maxBoundResult.difficulty);
    expect(tooLowResult.interval, greaterThan(tooHighResult.interval));
    // FSRS enables slight interval fuzzing by default; verify clamped bounds stay tightly aligned
    expect((tooLowResult.interval - minBoundResult.interval).abs(),
        lessThanOrEqualTo(10));
    expect((tooHighResult.interval - maxBoundResult.interval).abs(),
        lessThanOrEqualTo(5));
  });

  test('AppPreferences and SettingsProvider persist and clamp desiredRetention',
      () async {
    SharedPreferences.setMockInitialValues({});
    final prefs = AppPreferences();
    await prefs.init();

    expect(prefs.desiredRetention, FSRSScheduler.defaultDesiredRetention);

    final settings = SettingsProvider(preferences: prefs);
    await settings.loadSettings();
    expect(settings.desiredRetention, 0.90);

    await settings.setDesiredRetention(0.84);
    expect(settings.desiredRetention, 0.84);
    expect(prefs.desiredRetention, 0.84);

    await settings.setDesiredRetention(0.50);
    expect(settings.desiredRetention, 0.80);
    expect(prefs.desiredRetention, 0.80);

    await settings.setDesiredRetention(0.99);
    expect(settings.desiredRetention, 0.95);
    expect(prefs.desiredRetention, 0.95);
  });

  test(
      'StudyAnalyticsRepository.logReview populates rating, elapsedDays, and stateBefore',
      () async {
    final captured = <ReviewLog>[];
    final repo = StudyAnalyticsRepository(
      dao: _CapturingAnalyticsDao(captured),
    );

    final newCard = Flashcard(
      id: 'c-new',
      deckId: 'd-1',
      front: 'alpha',
      back: 'a',
    );
    await repo.logReview(
      before: newCard,
      after: newCard.copyWith(interval: 1),
      rating: ReviewRating.again,
      sessionId: 's-1',
      responseTimeMs: 900,
      reviewedAt: now,
    );

    final reviewCard = Flashcard(
      id: 'c-rev',
      deckId: 'd-1',
      front: 'beta',
      back: 'b',
      interval: 5,
      repetitions: 2,
      fsrsState: 1,
      lastReviewDate: now.subtract(const Duration(days: 5)),
    );
    await repo.logReview(
      before: reviewCard,
      after: reviewCard.copyWith(interval: 14),
      rating: ReviewRating.easy,
      sessionId: 's-1',
      responseTimeMs: 700,
      reviewedAt: now,
    );

    expect(captured, hasLength(2));
    expect(captured[0].rating, 1);
    expect(captured[0].elapsedDays, 0);
    expect(captured[0].stateBefore, isNull);

    expect(captured[1].rating, 4);
    expect(captured[1].elapsedDays, 5);
    expect(captured[1].stateBefore, 1);
  });
}

class _CapturingAnalyticsDao extends StudyAnalyticsDao {
  final List<ReviewLog> logs;
  _CapturingAnalyticsDao(this.logs);

  @override
  Future<void> insertReviewLog(
    ReviewLog log, {
    DatabaseExecutor? executor,
  }) async {
    logs.add(log);
  }
}
