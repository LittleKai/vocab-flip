import 'dart:async';
import 'package:flutter_test/flutter_test.dart';
import 'package:flutter_dotenv/flutter_dotenv.dart';
import 'package:shared_preferences/shared_preferences.dart';
import 'package:sqflite_common_ffi/sqflite_ffi.dart';
import 'package:vocabflip/core/constants/app_constants.dart';
import 'package:vocabflip/core/utils/spaced_repetition.dart';
import 'package:vocabflip/data/auth/alpha_auth_session.dart';
import 'package:vocabflip/data/local/daos/sync_queue_dao.dart';
import 'package:vocabflip/data/local/database/flashcard_dao.dart';
import 'package:vocabflip/data/local/database/study_analytics_dao.dart';
import 'package:vocabflip/data/local/preferences/app_preferences.dart';
import 'package:vocabflip/data/models/deck.dart';
import 'package:vocabflip/data/models/flashcard.dart';
import 'package:vocabflip/data/models/review_log.dart';
import 'package:vocabflip/data/models/study_session.dart';
import 'package:vocabflip/data/models/sync_queue_item.dart';
import 'package:vocabflip/data/repositories/deck_repository.dart';
import 'package:vocabflip/data/repositories/flashcard_repository.dart';
import 'package:vocabflip/data/repositories/study_analytics_repository.dart';
import 'package:vocabflip/presentation/providers/study_provider.dart';

class MemoryCards extends FlashcardRepository {
  final Map<String, Flashcard> cards;
  Completer<void>? reviewGate;
  Object? loadError;
  int reviewCount = 0;

  MemoryCards(List<Flashcard> items) : cards = {for (final c in items) c.id: c};

  @override
  Future<List<Flashcard>> getDueFlashcards(String deckId, {int? limit}) async {
    if (loadError != null) throw loadError!;
    return cards.values.toList();
  }

  @override
  Future<List<Flashcard>> getFlashcardsByDeckId(String deckId) async {
    if (loadError != null) throw loadError!;
    return cards.values.toList();
  }

  @override
  Future<Flashcard> reviewFlashcard(
    Flashcard card,
    ReviewRating rating, {
    double? desiredRetention,
    Future<void> Function(Transaction txn, Flashcard updatedFlashcard)?
        onBeforeCommit,
  }) async {
    reviewCount++;
    await reviewGate?.future;
    final updated = card.copyWith(repetitions: card.repetitions + 1);
    cards[card.id] = updated;
    return updated;
  }
}

class MemoryAnalytics extends StudyAnalyticsRepository {
  final List<(String, String, String)> reviews = [];
  final List<StudySession> starts = [];
  final List<StudySession> completions = [];
  Completer<void>? completionGate;
  Object? completionError;

  @override
  Future<void> startSession(StudySession session) async {
    starts.add(session);
  }

  @override
  Future<void> completeSession(StudySession session) async {
    completions.add(session);
    await completionGate?.future;
    if (completionError != null) throw completionError!;
  }

  @override
  Future<void> logReview({
    required Flashcard before,
    required Flashcard after,
    required ReviewRating rating,
    required String sessionId,
    required int responseTimeMs,
    DateTime? reviewedAt,
    DatabaseExecutor? executor,
  }) async =>
      reviews.add((before.id, after.id, sessionId));
}

void main() {
  setUp(() async {
    dotenv.testLoad(fileInput: '');
    SharedPreferences.setMockInitialValues({});
    await AppPreferences().init();
  });

  StudyProvider create(MemoryCards cards, MemoryAnalytics analytics) =>
      StudyProvider(
          flashcardRepository: cards, studyAnalyticsRepository: analytics)
        ..toggleShuffleMode();

  test('pending review rejects duplicate rating, skip and reset', () async {
    final cards = MemoryCards([
      Flashcard(id: 'a', deckId: 'deck', front: 'A', back: 'a'),
      Flashcard(id: 'b', deckId: 'deck', front: 'B', back: 'b'),
    ]);
    final analytics = MemoryAnalytics();
    final provider = create(cards, analytics);
    await provider.startStudySession('deck');
    final sessionId = provider.currentSession!.id;
    cards.reviewGate = Completer<void>();
    final review = provider.rateCard(ReviewRating.good);
    final duplicate = provider.rateCard(ReviewRating.easy);
    provider.skipCard();
    provider.reset();
    await provider.startStudySession('deck', forceReload: true);
    expect(provider.currentCard?.id, 'a');
    expect(provider.currentSession!.id, sessionId);
    expect(cards.reviewCount, 1);
    cards.reviewGate!.complete();
    await Future.wait([review, duplicate]);
    expect(provider.currentCard?.id, 'b');
    expect(provider.cardsStudied, 1);
    expect(analytics.reviews, [('a', 'a', sessionId)]);
  });

  test('a delayed rating cannot apply to the next attempt after Skip',
      () async {
    final cards = MemoryCards([
      Flashcard(id: 'a', deckId: 'deck', front: 'A', back: 'a'),
      Flashcard(id: 'b', deckId: 'deck', front: 'B', back: 'b'),
    ]);
    final analytics = MemoryAnalytics();
    final provider = create(cards, analytics);
    await provider.startStudySession('deck');
    final oldAttempt = provider.attempt;
    provider.skipCard();
    await provider.rateCard(ReviewRating.good, attempt: oldAttempt);
    expect(provider.currentCard?.id, 'b');
    expect(cards.reviewCount, 0);
    expect(analytics.reviews, isEmpty);
    await provider.rateCard(ReviewRating.good, attempt: provider.attempt);
    expect(cards.cards['b']!.repetitions, 1);
  });

  test('Study Again reloads unique cards with their latest saved progress',
      () async {
    final cards = MemoryCards([
      Flashcard(id: 'a', deckId: 'deck', front: 'A', back: 'a'),
    ]);
    final provider = create(cards, MemoryAnalytics());
    await provider.startStudySession('deck');
    await provider.rateCard(ReviewRating.again);
    await provider.rateCard(ReviewRating.easy);
    expect(cards.cards['a']!.repetitions, 2);
    await provider.startStudySession('deck', forceReload: true);
    expect(provider.studyQueue.length, 1);
    expect(provider.currentCard!.repetitions, 2);
    await provider.rateCard(ReviewRating.easy);
    expect(cards.cards['a']!.repetitions, 3);
  });

  test('pending exit completion rejects duplicate saves, reset and restart',
      () async {
    final cards = MemoryCards([
      Flashcard(id: 'a', deckId: 'deck', front: 'A', back: 'a'),
      Flashcard(id: 'b', deckId: 'deck', front: 'B', back: 'b'),
    ]);
    final analytics = MemoryAnalytics();
    final provider = create(cards, analytics);
    await provider.startStudySession('deck');
    await provider.rateCard(ReviewRating.good);
    final sessionId = provider.currentSession!.id;
    await Future<void>.delayed(const Duration(milliseconds: 1100));
    analytics.completionGate = Completer<void>();
    final exit = provider.saveAndCompleteSession();
    final duplicate = provider.saveAndCompleteSession();
    provider.reset();
    await provider.startStudySession('deck', forceReload: true);
    final wasSubmitting = provider.isSubmitting;
    final retainedSessionId = provider.currentSession?.id;
    analytics.completionGate!.complete();
    await Future.wait([exit, duplicate]);
    expect(wasSubmitting, isTrue);
    expect(retainedSessionId, sessionId);
    expect(analytics.completions.map((session) => session.id), [sessionId]);
    expect(
        analytics.completions.single.totalTimeSeconds, greaterThanOrEqualTo(1));
    expect(AppPreferences().totalStudyTime,
        analytics.completions.single.totalTimeSeconds);
    expect(provider.state, StudyState.idle);
  });

  test('closing an already completed session does not add its study time twice',
      () async {
    final analytics = MemoryAnalytics();
    final provider = create(
        MemoryCards([
          Flashcard(id: 'a', deckId: 'deck', front: 'A', back: 'a'),
        ]),
        analytics);
    await provider.startStudySession('deck');
    await provider.rateCard(ReviewRating.easy);
    await provider.saveAndCompleteSession();
    expect(analytics.completions, hasLength(1));
    expect(provider.state, StudyState.idle);
  });

  test('disposing during exit completion ignores the obsolete continuation',
      () async {
    final analytics = MemoryAnalytics();
    final provider = create(
        MemoryCards([
          Flashcard(id: 'a', deckId: 'deck', front: 'A', back: 'a'),
          Flashcard(id: 'b', deckId: 'deck', front: 'B', back: 'b'),
        ]),
        analytics);
    await provider.startStudySession('deck');
    await provider.rateCard(ReviewRating.good);
    analytics.completionGate = Completer<void>();
    final exit = provider.saveAndCompleteSession();
    provider.dispose();
    analytics.completionGate!.complete();
    await expectLater(exit, completes);
    expect(AppPreferences().totalStudyTime, 0);
  });

  test('failed exit completion releases the lock and retains the session',
      () async {
    final analytics = MemoryAnalytics();
    final provider = create(
        MemoryCards([
          Flashcard(id: 'a', deckId: 'deck', front: 'A', back: 'a'),
          Flashcard(id: 'b', deckId: 'deck', front: 'B', back: 'b'),
        ]),
        analytics);
    await provider.startStudySession('deck');
    await provider.rateCard(ReviewRating.good);
    final sessionId = provider.currentSession!.id;
    analytics.completionError = StateError('fixture completion failure');
    await expectLater(provider.saveAndCompleteSession(), throwsStateError);
    expect(provider.isSubmitting, isFalse);
    expect(provider.currentSession!.id, sessionId);
    expect(provider.currentSession!.isComplete, isFalse);
    analytics.completionError = null;
    await provider.saveAndCompleteSession();
    expect(provider.state, StudyState.idle);
  });

  test('startStudySession enforces separate new/review quotas with reviews first',
      () async {
    await AppPreferences().setNewCardsPerDay(1);
    await AppPreferences().setReviewCardsPerDay(2);
    final now = DateTime.now();
    final cards = MemoryCards([
      Flashcard(
        id: 'new-1',
        deckId: 'deck',
        front: 'N1',
        back: 'n1',
        repetitions: 0,
        createdAt: now.subtract(const Duration(days: 3)),
      ),
      Flashcard(
        id: 'new-2',
        deckId: 'deck',
        front: 'N2',
        back: 'n2',
        repetitions: 0,
        createdAt: now.subtract(const Duration(days: 2)),
      ),
      Flashcard(
        id: 'rev-1',
        deckId: 'deck',
        front: 'R1',
        back: 'r1',
        repetitions: 2,
        nextReviewDate: now.subtract(const Duration(days: 2)),
      ),
      Flashcard(
        id: 'rev-2',
        deckId: 'deck',
        front: 'R2',
        back: 'r2',
        repetitions: 1,
        nextReviewDate: now.subtract(const Duration(hours: 2)),
      ),
      Flashcard(
        id: 'rev-3',
        deckId: 'deck',
        front: 'R3',
        back: 'r3',
        repetitions: 1,
        nextReviewDate: now.subtract(const Duration(minutes: 10)),
      ),
    ]);
    final provider = create(cards, MemoryAnalytics());

    await provider.startStudySession('deck');

    expect(provider.state, StudyState.studying);
    expect(provider.studyQueue.map((c) => c.id), ['rev-1', 'rev-2', 'new-1']);
  });

  test(
      'startStudySession marks isAllCaughtUp when deck has cards but none are due',
      () async {
    final future = DateTime.now().add(const Duration(days: 3));
    final cards = MemoryCards([
      Flashcard(
        id: 'a',
        deckId: 'deck',
        front: 'A',
        back: 'a',
        repetitions: 2,
        nextReviewDate: future,
      ),
    ]);
    final analytics = MemoryAnalytics();
    final provider = create(cards, analytics);

    await provider.startStudySession('deck');

    expect(provider.state, StudyState.completed);
    expect(provider.isAllCaughtUp, isTrue);
    expect(provider.isPracticeMode, isFalse);
    expect(provider.studyQueue, isEmpty);
    expect(cards.reviewCount, 0);
    expect(analytics.starts, isEmpty);
  });

  test('startPracticeSession practices cards without mutating FSRS or analytics',
      () async {
    final future = DateTime.now().add(const Duration(days: 5));
    final originalCard = Flashcard(
      id: 'a',
      deckId: 'deck',
      front: 'A',
      back: 'a',
      repetitions: 3,
      interval: 10,
      nextReviewDate: future,
    );
    final cards = MemoryCards([originalCard]);
    final analytics = MemoryAnalytics();
    final provider = create(cards, analytics);

    await provider.startPracticeSession('deck');

    expect(provider.state, StudyState.studying);
    expect(provider.isPracticeMode, isTrue);
    expect(provider.isAllCaughtUp, isFalse);
    expect(provider.currentSession, isNull);
    expect(analytics.starts, isEmpty);

    await provider.rateCard(ReviewRating.again);
    expect(provider.cardsStudied, 1);
    expect(provider.cardsIncorrect, 1);
    expect(provider.state, StudyState.studying);

    await provider.rateCard(ReviewRating.good);
    expect(provider.cardsStudied, 2);
    expect(provider.cardsCorrect, 1);
    expect(provider.state, StudyState.completed);
    expect(cards.reviewCount, 0);
    expect(cards.cards['a']!.repetitions, 3);
    expect(cards.cards['a']!.interval, 10);
    expect(cards.cards['a']!.nextReviewDate, future);
    expect(analytics.reviews, isEmpty);
    expect(analytics.completions, isEmpty);
    expect(AppPreferences().totalStudyTime, 0);
  });

  test('startStudySession enters error state when repository throws', () async {
    final cards = MemoryCards([])..loadError = StateError('network down');
    final provider = create(cards, MemoryAnalytics());

    await provider.startStudySession('deck');

    expect(provider.state, StudyState.error);
    expect(provider.isAllCaughtUp, isFalse);
  });

  group('native SQLite atomic rateCard persistence', () {
    late Database db;
    late SyncQueueDao queue;
    late FlashcardRepository cardRepo;
    late StudyAnalyticsRepository analyticsRepo;
    late Deck deck;
    late Flashcard card;

    setUp(() async {
      sqfliteFfiInit();
      deck = Deck(id: 'deck', name: 'Native Deck', sourceLanguage: 'en');
      card = Flashcard(id: 'card-1', deckId: 'deck', front: 'A', back: 'a');
      db = await databaseFactoryFfi.openDatabase(inMemoryDatabasePath);
      for (final entry in {
        AppConstants.tableDecks: deck.toMap(),
        AppConstants.tableFlashcards: card.toMap(),
        'sync_queue': SyncQueueItem(
          id: 'fixture',
          entityType: 'deck',
          entityId: 'deck',
          operation: 'CREATE',
        ).toMap(),
        AppConstants.tableStudySessions: StudySession(deckId: 'deck').toMap(),
        AppConstants.tableReviewLogs: ReviewLog(
          flashcardId: 'card-1',
          sessionId: 'session-1',
          quality: 4,
          easinessFactorBefore: 2.5,
          easinessFactorAfter: 2.5,
          intervalBefore: 0,
          intervalAfter: 1,
        ).toMap(),
      }.entries) {
        await db.execute(
          'CREATE TABLE ${entry.key} (${entry.value.keys.map((key) => '$key ${key == 'id' ? 'TEXT PRIMARY KEY' : ''}').join(',')})',
        );
      }
      queue = SyncQueueDao(database: db);
      cardRepo = FlashcardRepository(
        flashcardDao: _SqlFlashcardDao(db),
        syncQueueDao: queue,
      );
      analyticsRepo =
          StudyAnalyticsRepository(dao: StudyAnalyticsDao(database: db));
      AlphaAuthSession().setUser(userId: 'user-1');
      await DeckRepository(syncQueueDao: queue)
          .saveImportedDeck(deck, [card], ownerUserId: 'user-1');
      for (final item in await queue.getPendingItems()) {
        await queue.delete(item.id);
      }
    });

    tearDown(() async {
      AlphaAuthSession().clear();
      await db.close();
    });

    test(
        'rateCard commits FSRS card update, sync queue item, and single review_logs row atomically',
        () async {
      final provider = StudyProvider(
        flashcardRepository: cardRepo,
        studyAnalyticsRepository: analyticsRepo,
      )..toggleShuffleMode();

      await provider.startStudySession(deck.id);
      await provider.rateCard(ReviewRating.good);

      final storedCard = Flashcard.fromMap((await db.query(
        AppConstants.tableFlashcards,
        where: 'id = ?',
        whereArgs: [card.id],
      ))
          .single);
      final pending = await queue.getPendingItems();
      final logs = await db.query(AppConstants.tableReviewLogs);

      expect(provider.state, StudyState.completed);
      expect(provider.cardsStudied, 1);
      expect(provider.cardsCorrect, 1);
      expect(storedCard.repetitions, 1);
      expect(storedCard.stability, isNotNull);
      expect(pending.map((item) => '${item.entityType}:${item.operation}'),
          ['flashcard:UPDATE']);
      expect(logs, hasLength(1));
      expect(logs.single['flashcard_id'], card.id);
      expect(logs.single['session_id'], provider.currentSession!.id);
    });

    test(
        'rateCard rolls back FSRS update and sync queue when review_logs insert fails',
        () async {
      final provider = StudyProvider(
        flashcardRepository: cardRepo,
        studyAnalyticsRepository: analyticsRepo,
      )..toggleShuffleMode();

      await provider.startStudySession(deck.id);
      await db.execute(
          "CREATE TRIGGER fail_log BEFORE INSERT ON ${AppConstants.tableReviewLogs} BEGIN SELECT RAISE(ABORT, 'fixture log failure'); END");

      await provider.rateCard(ReviewRating.good);

      final storedCard = Flashcard.fromMap((await db.query(
        AppConstants.tableFlashcards,
        where: 'id = ?',
        whereArgs: [card.id],
      ))
          .single);
      expect(provider.state, StudyState.error);
      expect(provider.isSubmitting, isFalse);
      expect(provider.cardsStudied, 0);
      expect(provider.cardsCorrect, 0);
      expect(storedCard.repetitions, 0);
      expect(storedCard.stability, isNull);
      expect(storedCard.fsrsState, isNull);
      expect(await queue.getPendingItems(), isEmpty);
      expect(await db.query(AppConstants.tableReviewLogs), isEmpty);
    });
  });
}

class _SqlFlashcardDao extends FlashcardDao {
  final Database db;
  _SqlFlashcardDao(this.db) : super(database: db);

  @override
  Future<List<Flashcard>> getDueCards(String deckId, {int? limit}) async =>
      getByDeckId(deckId);

  @override
  Future<List<Flashcard>> getByDeckId(String deckId) async => (await db.query(
        AppConstants.tableFlashcards,
        where: 'deck_id = ?',
        whereArgs: [deckId],
      ))
          .map(Flashcard.fromMap)
          .toList();
}
