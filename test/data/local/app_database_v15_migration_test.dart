import 'dart:io';

import 'package:flutter_test/flutter_test.dart';
import 'package:path/path.dart' as p;
import 'package:sqflite_common_ffi/sqflite_ffi.dart';
import 'package:vocabflip/core/constants/app_constants.dart';
import 'package:vocabflip/data/local/database/app_database.dart';
import 'package:vocabflip/data/models/flashcard.dart';
import 'package:vocabflip/data/models/review_log.dart';

void main() {
  late Directory tempDir;

  setUpAll(() {
    sqfliteFfiInit();
  });

  setUp(() async {
    tempDir = await Directory.systemTemp.createTemp('vocabflip_v15_test_');
  });

  tearDown(() async {
    if (tempDir.existsSync()) {
      await tempDir.delete(recursive: true);
    }
  });

  Future<void> createV14Schema(Database db) async {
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
        last_review_date TEXT,
        FOREIGN KEY (deck_id) REFERENCES ${AppConstants.tableDecks}(id) ON DELETE CASCADE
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
        total_time_seconds INTEGER NOT NULL DEFAULT 0,
        FOREIGN KEY (deck_id) REFERENCES ${AppConstants.tableDecks}(id) ON DELETE CASCADE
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
        FOREIGN KEY (flashcard_id) REFERENCES ${AppConstants.tableFlashcards}(id) ON DELETE CASCADE,
        FOREIGN KEY (session_id) REFERENCES ${AppConstants.tableStudySessions}(id) ON DELETE CASCADE
      )
    ''');

    await db.execute('''
      CREATE TABLE sync_queue (
        id TEXT PRIMARY KEY,
        entity_type TEXT NOT NULL,
        entity_id TEXT NOT NULL,
        operation TEXT NOT NULL,
        payload TEXT,
        created_at TEXT NOT NULL
      )
    ''');
  }

  test(
      'upgrades v14 fixture to v15 preserving existing rows and supporting new nullable columns',
      () async {
    expect(AppConstants.databaseVersion, 15);
    final dbPath = p.join(tempDir.path, 'v14_to_v15.db');
    final now = DateTime.utc(2026, 12, 18, 10, 0);
    final lastReview = now.subtract(const Duration(days: 6));

    final v14Db = await databaseFactoryFfi.openDatabase(
      dbPath,
      options: OpenDatabaseOptions(
        version: 14,
        onCreate: (db, version) async {
          await createV14Schema(db);
          await db.insert(AppConstants.tableDecks, {
            'id': 'deck-1',
            'name': 'Core Deck',
            'source_language': 'en',
            'target_language': 'vi',
            'created_at': lastReview.toIso8601String(),
            'updated_at': lastReview.toIso8601String(),
          });
          await db.insert(AppConstants.tableFlashcards, {
            'id': 'card-existing',
            'deck_id': 'deck-1',
            'front': 'bank',
            'back': 'ngân hàng',
            'created_at': lastReview.toIso8601String(),
            'updated_at': lastReview.toIso8601String(),
            'easiness_factor': 2.5,
            'interval': 6,
            'repetitions': 3,
            'lapses': 0,
            'stability': 8.5,
            'difficulty': 4.8,
            'fsrs_state': 1,
            'fsrs_step': null,
            'next_review_date': now.toIso8601String(),
            'last_review_date': lastReview.toIso8601String(),
          });
          await db.insert(AppConstants.tableStudySessions, {
            'id': 'session-1',
            'deck_id': 'deck-1',
            'started_at': lastReview.toIso8601String(),
            'ended_at': lastReview.add(const Duration(minutes: 5)).toIso8601String(),
            'cards_studied': 1,
            'cards_correct': 1,
            'cards_incorrect': 0,
            'total_time_seconds': 300,
          });
          await db.insert(AppConstants.tableReviewLogs, {
            'id': 'log-existing',
            'flashcard_id': 'card-existing',
            'session_id': 'session-1',
            'reviewed_at': lastReview.toIso8601String(),
            'quality': 4,
            'response_time_ms': 1800,
            'easiness_factor_before': 2.5,
            'easiness_factor_after': 2.5,
            'interval_before': 1,
            'interval_after': 6,
          });
        },
      ),
    );
    await v14Db.close();

    final upgradedDb = await databaseFactoryFfi.openDatabase(
      dbPath,
      options: OpenDatabaseOptions(
        version: AppConstants.databaseVersion,
        onUpgrade: AppDatabase().upgradeForTest,
      ),
    );
    addTearDown(upgradedDb.close);

    // Existing flashcard survives intact with null sourceCardId
    final existingCard = Flashcard.fromMap((await upgradedDb.query(
      AppConstants.tableFlashcards,
      where: 'id = ?',
      whereArgs: ['card-existing'],
    ))
        .single);
    expect(existingCard.front, 'bank');
    expect(existingCard.back, 'ngân hàng');
    expect(existingCard.stability, 8.5);
    expect(existingCard.difficulty, 4.8);
    expect(existingCard.fsrsState, 1);
    expect(existingCard.fsrsStep, isNull);
    expect(existingCard.sourceCardId, isNull);

    // Existing review log survives intact with null v15 telemetry columns
    final existingLog = ReviewLog.fromMap((await upgradedDb.query(
      AppConstants.tableReviewLogs,
      where: 'id = ?',
      whereArgs: ['log-existing'],
    ))
        .single);
    expect(existingLog.quality, 4);
    expect(existingLog.responseTimeMs, 1800);
    expect(existingLog.intervalBefore, 1);
    expect(existingLog.intervalAfter, 6);
    expect(existingLog.rating, isNull);
    expect(existingLog.elapsedDays, isNull);
    expect(existingLog.stateBefore, isNull);

    // New columns accept writes and reads cleanly
    final importedCard = Flashcard(
      id: 'card-v15',
      deckId: 'deck-1',
      sourceCardId: 'pub-card-99',
      front: 'bank',
      back: 'bờ sông',
      createdAt: now,
      updatedAt: now,
    );
    await upgradedDb.insert(AppConstants.tableFlashcards, importedCard.toMap());
    final restoredCard = Flashcard.fromMap((await upgradedDb.query(
      AppConstants.tableFlashcards,
      where: 'id = ?',
      whereArgs: ['card-v15'],
    ))
        .single);
    expect(restoredCard.sourceCardId, 'pub-card-99');
    expect(restoredCard.back, 'bờ sông');

    final v15Log = ReviewLog(
      id: 'log-v15',
      flashcardId: 'card-existing',
      sessionId: 'session-1',
      reviewedAt: now,
      quality: 4,
      responseTimeMs: 1200,
      easinessFactorBefore: 2.5,
      easinessFactorAfter: 2.5,
      intervalBefore: 6,
      intervalAfter: 18,
      rating: 3,
      elapsedDays: 6,
      stateBefore: 1,
    );
    await upgradedDb.insert(AppConstants.tableReviewLogs, v15Log.toMap());
    final restoredLog = ReviewLog.fromMap((await upgradedDb.query(
      AppConstants.tableReviewLogs,
      where: 'id = ?',
      whereArgs: ['log-v15'],
    ))
        .single);
    expect(restoredLog.rating, 3);
    expect(restoredLog.elapsedDays, 6);
    expect(restoredLog.stateBefore, 1);

    // Re-running v14 -> v15 upgrade is idempotent
    await AppDatabase().upgradeForTest(upgradedDb, 14, 15);
    expect(
      (await upgradedDb.query(AppConstants.tableFlashcards)).length,
      2,
    );
    expect(
      (await upgradedDb.query(AppConstants.tableReviewLogs)).length,
      2,
    );
  });
}
