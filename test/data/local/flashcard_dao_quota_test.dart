import 'package:flutter_dotenv/flutter_dotenv.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:sqflite_common_ffi/sqflite_ffi.dart';
import 'package:vocabflip/core/constants/app_constants.dart';
import 'package:vocabflip/data/local/database/flashcard_dao.dart';
import 'package:vocabflip/data/models/deck.dart';
import 'package:vocabflip/data/models/flashcard.dart';
import 'package:vocabflip/data/models/review_log.dart';
import 'package:vocabflip/data/models/study_session.dart';
import 'package:vocabflip/data/repositories/flashcard_repository.dart';

void main() {
  late Database db;
  late FlashcardDao dao;
  late FlashcardRepository repository;

  setUpAll(() {
    dotenv.testLoad(fileInput: '');
    sqfliteFfiInit();
  });

  setUp(() async {
    db = await databaseFactoryFfi.openDatabase(inMemoryDatabasePath);

    await db.execute('''
      CREATE TABLE ${AppConstants.tableDecks} (
        id TEXT PRIMARY KEY,
        name TEXT NOT NULL,
        description TEXT,
        source_language TEXT NOT NULL,
        target_language TEXT NOT NULL DEFAULT 'vi',
        created_at TEXT NOT NULL,
        updated_at TEXT NOT NULL,
        linked_public_deck_id TEXT,
        linked_version INTEGER,
        is_published INTEGER DEFAULT 0,
        published_deck_id TEXT,
        was_imported INTEGER DEFAULT 0,
        show_back_first INTEGER DEFAULT 0,
        front_fields TEXT DEFAULT 'word,phonetic',
        back_fields TEXT DEFAULT 'meaning,example,notes',
        image_display_mode TEXT DEFAULT 'both',
        image_path TEXT,
        auto_play_tts_on_flip INTEGER DEFAULT 1,
        category TEXT,
        tags TEXT
      )
    ''');

    await db.execute('''
      CREATE TABLE ${AppConstants.tableFlashcards} (
        id TEXT PRIMARY KEY,
        deck_id TEXT NOT NULL,
        source_card_id TEXT,
        front TEXT NOT NULL,
        front_phonetic TEXT,
        back TEXT NOT NULL,
        example TEXT,
        notes TEXT,
        image_url TEXT,
        front_image_url TEXT,
        back_image_url TEXT,
        share_image INTEGER DEFAULT 1,
        tags TEXT,
        created_at TEXT NOT NULL,
        updated_at TEXT NOT NULL,
        easiness_factor REAL NOT NULL DEFAULT 2.5,
        interval INTEGER NOT NULL DEFAULT 0,
        repetitions INTEGER NOT NULL DEFAULT 0,
        lapses INTEGER NOT NULL DEFAULT 0,
        stability REAL,
        difficulty REAL,
        fsrs_state INTEGER,
        fsrs_step INTEGER,
        next_review_date TEXT,
        last_review_date TEXT
      )
    ''');

    await db.execute('''
      CREATE TABLE ${AppConstants.tableStudySessions} (
        id TEXT PRIMARY KEY,
        deck_id TEXT NOT NULL,
        started_at TEXT NOT NULL,
        ended_at TEXT,
        cards_studied INTEGER NOT NULL DEFAULT 0,
        cards_correct INTEGER NOT NULL DEFAULT 0,
        cards_incorrect INTEGER NOT NULL DEFAULT 0,
        total_time_seconds INTEGER NOT NULL DEFAULT 0
      )
    ''');

    await db.execute('''
      CREATE TABLE ${AppConstants.tableReviewLogs} (
        id TEXT PRIMARY KEY,
        flashcard_id TEXT NOT NULL,
        session_id TEXT NOT NULL,
        reviewed_at TEXT NOT NULL,
        quality INTEGER NOT NULL,
        response_time_ms INTEGER NOT NULL DEFAULT 0,
        easiness_factor_before REAL NOT NULL,
        easiness_factor_after REAL NOT NULL,
        interval_before INTEGER NOT NULL,
        interval_after INTEGER NOT NULL,
        rating INTEGER,
        elapsed_days INTEGER,
        state_before INTEGER
      )
    ''');

    await db.insert(
      AppConstants.tableDecks,
      Deck(id: 'deck-1', name: 'Deck 1', sourceLanguage: 'en').toMap(),
    );
    await db.insert(
      AppConstants.tableDecks,
      Deck(id: 'deck-2', name: 'Deck 2', sourceLanguage: 'en').toMap(),
    );

    dao = FlashcardDao(database: db);
    repository = FlashcardRepository(flashcardDao: dao);
  });

  tearDown(() async {
    await db.close();
  });

  test('getDueReviewCards orders most overdue first and respects limit',
      () async {
    final now = DateTime(2026, 6, 15, 12, 0);
    await dao.insertBatch([
      Flashcard(
        id: 'rev-older',
        deckId: 'deck-1',
        front: 'Old',
        back: 'Old',
        repetitions: 3,
        nextReviewDate: now.subtract(const Duration(days: 5)),
      ),
      Flashcard(
        id: 'rev-recent',
        deckId: 'deck-1',
        front: 'Recent',
        back: 'Recent',
        repetitions: 2,
        nextReviewDate: now.subtract(const Duration(hours: 2)),
      ),
      Flashcard(
        id: 'rev-future',
        deckId: 'deck-1',
        front: 'Future',
        back: 'Future',
        repetitions: 2,
        nextReviewDate: now.add(const Duration(days: 2)),
      ),
      Flashcard(
        id: 'new-unseen',
        deckId: 'deck-1',
        front: 'New',
        back: 'New',
        repetitions: 0,
      ),
    ]);

    final allDueReviews = await dao.getDueReviewCards('deck-1', now: now);
    expect(allDueReviews.map((c) => c.id), ['rev-older', 'rev-recent']);

    final capped = await dao.getDueReviewCards('deck-1', limit: 1, now: now);
    expect(capped.map((c) => c.id), ['rev-older']);
  });

  test('getNewCards returns unseen due cards ordered by created_at ASC',
      () async {
    final now = DateTime(2026, 6, 15, 12, 0);
    await dao.insertBatch([
      Flashcard(
        id: 'new-2',
        deckId: 'deck-1',
        front: 'Second',
        back: '2',
        repetitions: 0,
        createdAt: DateTime(2026, 6, 10, 10, 0),
      ),
      Flashcard(
        id: 'new-1',
        deckId: 'deck-1',
        front: 'First',
        back: '1',
        repetitions: 0,
        createdAt: DateTime(2026, 6, 10, 9, 0),
      ),
      Flashcard(
        id: 'new-future',
        deckId: 'deck-1',
        front: 'Delayed',
        back: '3',
        repetitions: 0,
        createdAt: DateTime(2026, 6, 10, 8, 0),
        nextReviewDate: now.add(const Duration(hours: 4)),
      ),
      Flashcard(
        id: 'rev-1',
        deckId: 'deck-1',
        front: 'Reviewed',
        back: 'R',
        repetitions: 1,
        nextReviewDate: now.subtract(const Duration(hours: 1)),
      ),
    ]);

    final newCards = await dao.getNewCards('deck-1', now: now);
    expect(newCards.map((c) => c.id), ['new-1', 'new-2']);

    final limited = await dao.getNewCards('deck-1', limit: 1, now: now);
    expect(limited.map((c) => c.id), ['new-1']);
  });

  test(
      'countNewCardsStudiedToday counts distinct cards in deck studied with interval_before=0 today',
      () async {
    final now = DateTime(2026, 6, 15, 14, 30);
    final todayMorning = DateTime(2026, 6, 15, 9, 0);
    final yesterday = DateTime(2026, 6, 14, 23, 59);

    await dao.insertBatch([
      Flashcard(id: 'c1', deckId: 'deck-1', front: 'A', back: 'a'),
      Flashcard(id: 'c2', deckId: 'deck-1', front: 'B', back: 'b'),
      Flashcard(id: 'c3', deckId: 'deck-1', front: 'C', back: 'c'),
      Flashcard(id: 'other', deckId: 'deck-2', front: 'D', back: 'd'),
    ]);

    final session = StudySession(id: 's1', deckId: 'deck-1');
    await db.insert(AppConstants.tableStudySessions, session.toMap());

    // c1 reviewed twice today with interval_before = 0 (e.g., Again then Good) -> counts as 1
    for (final time in [
      todayMorning,
      todayMorning.add(const Duration(minutes: 5)),
    ]) {
      await db.insert(
        AppConstants.tableReviewLogs,
        ReviewLog(
          flashcardId: 'c1',
          sessionId: 's1',
          reviewedAt: time,
          quality: 3,
          easinessFactorBefore: 2.5,
          easinessFactorAfter: 2.5,
          intervalBefore: 0,
          intervalAfter: 1,
        ).toMap(),
      );
    }

    // c2 reviewed today as an existing review card (interval_before > 0) -> excluded
    await db.insert(
      AppConstants.tableReviewLogs,
      ReviewLog(
        flashcardId: 'c2',
        sessionId: 's1',
        reviewedAt: todayMorning,
        quality: 4,
        easinessFactorBefore: 2.5,
        easinessFactorAfter: 2.5,
        intervalBefore: 4,
        intervalAfter: 10,
      ).toMap(),
    );

    // c3 reviewed yesterday with interval_before = 0 -> excluded
    await db.insert(
      AppConstants.tableReviewLogs,
      ReviewLog(
        flashcardId: 'c3',
        sessionId: 's1',
        reviewedAt: yesterday,
        quality: 4,
        easinessFactorBefore: 2.5,
        easinessFactorAfter: 2.5,
        intervalBefore: 0,
        intervalAfter: 1,
      ).toMap(),
    );

    // other deck card reviewed today -> excluded
    await db.insert(
      AppConstants.tableReviewLogs,
      ReviewLog(
        flashcardId: 'other',
        sessionId: 's1',
        reviewedAt: todayMorning,
        quality: 4,
        easinessFactorBefore: 2.5,
        easinessFactorAfter: 2.5,
        intervalBefore: 0,
        intervalAfter: 1,
      ).toMap(),
    );

    final count = await dao.countNewCardsStudiedToday('deck-1', now: now);
    expect(count, 1);
  });

  test(
      'getStudyQueueCards prioritizes due reviews first and subtracts new cards studied today',
      () async {
    final now = DateTime(2026, 6, 15, 14, 0);
    await dao.insertBatch([
      Flashcard(
        id: 'studied-today',
        deckId: 'deck-1',
        front: 'Done',
        back: 'Done',
        repetitions: 1,
        nextReviewDate: now.add(const Duration(days: 1)),
      ),
      Flashcard(
        id: 'rev-1',
        deckId: 'deck-1',
        front: 'R1',
        back: 'R1',
        repetitions: 2,
        nextReviewDate: now.subtract(const Duration(days: 3)),
      ),
      Flashcard(
        id: 'rev-2',
        deckId: 'deck-1',
        front: 'R2',
        back: 'R2',
        repetitions: 1,
        nextReviewDate: now.subtract(const Duration(days: 1)),
      ),
      Flashcard(
        id: 'rev-3',
        deckId: 'deck-1',
        front: 'R3',
        back: 'R3',
        repetitions: 1,
        nextReviewDate: now.subtract(const Duration(hours: 1)),
      ),
      Flashcard(
        id: 'new-1',
        deckId: 'deck-1',
        front: 'N1',
        back: 'N1',
        repetitions: 0,
        createdAt: DateTime(2026, 6, 1, 1),
      ),
      Flashcard(
        id: 'new-2',
        deckId: 'deck-1',
        front: 'N2',
        back: 'N2',
        repetitions: 0,
        createdAt: DateTime(2026, 6, 1, 2),
      ),
      Flashcard(
        id: 'new-3',
        deckId: 'deck-1',
        front: 'N3',
        back: 'N3',
        repetitions: 0,
        createdAt: DateTime(2026, 6, 1, 3),
      ),
    ]);

    // 1 new card already studied today -> with newLimit=2, only 1 new card left.
    await db.insert(
      AppConstants.tableReviewLogs,
      ReviewLog(
        flashcardId: 'studied-today',
        sessionId: 's1',
        reviewedAt: DateTime(2026, 6, 15, 10, 0),
        quality: 4,
        easinessFactorBefore: 2.5,
        easinessFactorAfter: 2.5,
        intervalBefore: 0,
        intervalAfter: 1,
      ).toMap(),
    );

    final queue = await repository.getStudyQueueCards(
      'deck-1',
      newLimit: 2,
      reviewLimit: 2,
      now: now,
    );

    // 2 most overdue reviews first, then 1 remaining new card (never starved!)
    expect(queue.map((c) => c.id), ['rev-1', 'rev-2', 'new-1']);

    // When newLimit is already exhausted (newLimit=1, 1 studied today), 0 new cards included
    final reviewsOnly = await repository.getStudyQueueCards(
      'deck-1',
      newLimit: 1,
      reviewLimit: 5,
      now: now,
    );
    expect(reviewsOnly.map((c) => c.id), ['rev-1', 'rev-2', 'rev-3']);
  });
}
