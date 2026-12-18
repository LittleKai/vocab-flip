import 'dart:io';

import 'package:flutter_test/flutter_test.dart';
import 'package:path/path.dart' as p;
import 'package:sqflite_common_ffi/sqflite_ffi.dart';
import 'package:vocabflip/core/constants/app_constants.dart';
import 'package:vocabflip/core/utils/fsrs_scheduler.dart';
import 'package:vocabflip/core/utils/spaced_repetition.dart';
import 'package:vocabflip/data/local/database/app_database.dart';
import 'package:vocabflip/data/models/flashcard.dart';

void main() {
  late Directory tempDir;

  setUpAll(() {
    sqfliteFfiInit();
  });

  setUp(() async {
    tempDir = await Directory.systemTemp.createTemp('vocabflip_v14_test_');
  });

  tearDown(() async {
    if (tempDir.existsSync()) {
      await tempDir.delete(recursive: true);
    }
  });

  Future<void> createV12Schema(Database db) async {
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
        next_review_date TEXT,
        last_review_date TEXT,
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
        interval_after INTEGER NOT NULL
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

  Future<void> createV13Schema(Database db) async {
    await createV12Schema(db);
    await db.execute(
      'ALTER TABLE ${AppConstants.tableFlashcards} ADD COLUMN stability REAL',
    );
    await db.execute(
      'ALTER TABLE ${AppConstants.tableFlashcards} ADD COLUMN difficulty REAL',
    );
    await db.execute(
      'ALTER TABLE ${AppConstants.tableFlashcards} ADD COLUMN fsrs_state INTEGER',
    );
    await db.execute(
      'ALTER TABLE ${AppConstants.tableFlashcards} ADD COLUMN fsrs_step INTEGER',
    );
  }

  Future<void> insertDeck(Database db, DateTime now) async {
    await db.insert(AppConstants.tableDecks, {
      'id': 'deck-1',
      'name': 'Migration Deck',
      'source_language': 'en',
      'target_language': 'vi',
      'created_at': now.toIso8601String(),
      'updated_at': now.toIso8601String(),
    });
  }

  test('upgrades v12 SM-2 cards directly to v14 with review state and null step',
      () async {
    expect(AppConstants.databaseVersion, greaterThanOrEqualTo(14));
    final dbPath = p.join(tempDir.path, 'v12_upgrade.db');
    final now = DateTime.utc(2026, 10, 23, 12);
    final lastReview = now.subtract(const Duration(days: 14));

    final v12Db = await databaseFactoryFfi.openDatabase(
      dbPath,
      options: OpenDatabaseOptions(
        version: 12,
        onCreate: (db, version) async {
          await createV12Schema(db);
          await insertDeck(db, now);
          await db.insert(AppConstants.tableFlashcards, {
            'id': 'mature-card',
            'deck_id': 'deck-1',
            'front': 'ubiquitous',
            'back': 'phổ biến khắp nơi',
            'created_at': lastReview.toIso8601String(),
            'updated_at': lastReview.toIso8601String(),
            'easiness_factor': 2.5,
            'interval': 14,
            'repetitions': 4,
            'lapses': 0,
            'next_review_date': now.toIso8601String(),
            'last_review_date': lastReview.toIso8601String(),
          });
          await db.insert(AppConstants.tableFlashcards, {
            'id': 'new-card',
            'deck_id': 'deck-1',
            'front': 'ephemeral',
            'back': 'ngắn ngủi',
            'created_at': now.toIso8601String(),
            'updated_at': now.toIso8601String(),
            'easiness_factor': 2.5,
            'interval': 0,
            'repetitions': 0,
            'lapses': 0,
          });
        },
      ),
    );
    await v12Db.close();

    final upgradedDb = await databaseFactoryFfi.openDatabase(
      dbPath,
      options: OpenDatabaseOptions(
        version: AppConstants.databaseVersion,
        onUpgrade: AppDatabase().upgradeForTest,
      ),
    );
    addTearDown(upgradedDb.close);

    final matureRow = (await upgradedDb.query(
      AppConstants.tableFlashcards,
      where: 'id = ?',
      whereArgs: ['mature-card'],
    ))
        .single;
    final newRow = (await upgradedDb.query(
      AppConstants.tableFlashcards,
      where: 'id = ?',
      whereArgs: ['new-card'],
    ))
        .single;

    final matureCard = Flashcard.fromMap(matureRow);
    final newCard = Flashcard.fromMap(newRow);

    expect(matureCard.fsrsState, 1);
    expect(matureCard.fsrsStep, isNull);
    expect(matureCard.stability, 14.0);
    expect(matureCard.difficulty, closeTo(5.008, 0.001));

    expect(newCard.fsrsState, isNull);
    expect(newCard.fsrsStep, isNull);
    expect(newCard.stability, isNull);
    expect(newCard.difficulty, isNull);

    final scheduler = FSRSScheduler();
    final goodResult =
        scheduler.review(matureCard.srsState, ReviewRating.good, now);
    final hardResult =
        scheduler.review(matureCard.srsState, ReviewRating.hard, now);

    expect(goodResult.fsrsState, 1);
    expect(goodResult.fsrsStep, isNull);
    expect(goodResult.interval, greaterThan(1));

    expect(hardResult.fsrsState, 1);
    expect(hardResult.fsrsStep, isNull);
    expect(hardResult.interval, greaterThan(1));
  });

  test(
      'upgrades v13 to v14 repairing untouched SM-2 cards without altering genuine FSRS relearning cards',
      () async {
    final dbPath = p.join(tempDir.path, 'v13_upgrade.db');
    final now = DateTime.utc(2026, 10, 23, 12);
    final lastReview = now.subtract(const Duration(days: 14));
    final relearnReview = now.subtract(const Duration(minutes: 10));

    final v13Db = await databaseFactoryFfi.openDatabase(
      dbPath,
      options: OpenDatabaseOptions(
        version: 13,
        onCreate: (db, version) async {
          await createV13Schema(db);
          await insertDeck(db, now);
          await db.insert(AppConstants.tableFlashcards, {
            'id': 'v13-migrated-sm2',
            'deck_id': 'deck-1',
            'front': 'resilient',
            'back': 'kiên cường',
            'created_at': lastReview.toIso8601String(),
            'updated_at': lastReview.toIso8601String(),
            'easiness_factor': 2.5,
            'interval': 14,
            'repetitions': 4,
            'lapses': 0,
            'stability': 14.0,
            'difficulty': 5.008,
            'fsrs_state': 2,
            'fsrs_step': 0,
            'next_review_date': now.toIso8601String(),
            'last_review_date': lastReview.toIso8601String(),
          });
          await db.insert(AppConstants.tableFlashcards, {
            'id': 'genuine-relearning',
            'deck_id': 'deck-1',
            'front': 'tenacious',
            'back': 'bền bỉ',
            'created_at': lastReview.toIso8601String(),
            'updated_at': relearnReview.toIso8601String(),
            'easiness_factor': 2.5,
            'interval': 1,
            'repetitions': 5,
            'lapses': 1,
            'stability': 3.42,
            'difficulty': 6.2,
            'fsrs_state': 2,
            'fsrs_step': 0,
            'next_review_date': now.toIso8601String(),
            'last_review_date': relearnReview.toIso8601String(),
          });
        },
      ),
    );
    await v13Db.close();

    final upgradedDb = await databaseFactoryFfi.openDatabase(
      dbPath,
      options: OpenDatabaseOptions(
        version: AppConstants.databaseVersion,
        onUpgrade: AppDatabase().upgradeForTest,
      ),
    );
    addTearDown(upgradedDb.close);

    final repairedCard = Flashcard.fromMap((await upgradedDb.query(
      AppConstants.tableFlashcards,
      where: 'id = ?',
      whereArgs: ['v13-migrated-sm2'],
    ))
        .single);
    final relearningCard = Flashcard.fromMap((await upgradedDb.query(
      AppConstants.tableFlashcards,
      where: 'id = ?',
      whereArgs: ['genuine-relearning'],
    ))
        .single);

    expect(repairedCard.fsrsState, 1);
    expect(repairedCard.fsrsStep, isNull);
    expect(repairedCard.stability, 14.0);

    expect(relearningCard.fsrsState, 2);
    expect(relearningCard.fsrsStep, 0);
    expect(relearningCard.stability, 3.42);

    final scheduler = FSRSScheduler();
    final goodResult =
        scheduler.review(repairedCard.srsState, ReviewRating.good, now);
    final hardResult =
        scheduler.review(repairedCard.srsState, ReviewRating.hard, now);

    expect(goodResult.fsrsState, 1);
    expect(goodResult.fsrsStep, isNull);
    expect(goodResult.interval, greaterThan(1));

    expect(hardResult.fsrsState, 1);
    expect(hardResult.fsrsStep, isNull);
    expect(hardResult.interval, greaterThan(1));

    final relearningHard =
        scheduler.review(relearningCard.srsState, ReviewRating.hard, now);
    expect(relearningHard.fsrsState, 2);
    expect(relearningHard.fsrsStep, 0);
    expect(relearningHard.interval, 0);
  });
}
