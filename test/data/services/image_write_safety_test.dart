import 'dart:io';

import 'package:excel/excel.dart';
import 'package:flutter/services.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:flutter_dotenv/flutter_dotenv.dart';
import 'package:path/path.dart' as p;
import 'package:sqflite_common_ffi/sqflite_ffi.dart';
import 'package:vocabflip/core/constants/app_constants.dart';
import 'package:vocabflip/data/auth/alpha_auth_session.dart';
import 'package:vocabflip/data/local/daos/sync_queue_dao.dart';
import 'package:vocabflip/data/models/deck.dart';
import 'package:vocabflip/data/models/flashcard.dart';
import 'package:vocabflip/data/models/sync_queue_item.dart';
import 'package:vocabflip/data/repositories/deck_repository.dart';
import 'package:vocabflip/data/repositories/flashcard_repository.dart';
import 'package:vocabflip/data/services/excel_service.dart';
import 'package:vocabflip/data/services/image_service.dart';
import 'package:vocabflip/presentation/providers/flashcard_provider.dart';

class _TrackingImageService implements ImageService {
  final ImageService _delegate;
  final List<List<String>> cleanupCalls = [];
  final bool throwOnCleanup;

  _TrackingImageService({this.throwOnCleanup = false})
      : _delegate = ImageService();

  @override
  Future<int> cleanupOrphanedImages(List<String> usedImagePaths) async {
    cleanupCalls.add(List<String>.from(usedImagePaths));
    if (throwOnCleanup) {
      throw StateError('cleanup boom');
    }
    return _delegate.cleanupOrphanedImages(usedImagePaths);
  }

  @override
  dynamic noSuchMethod(Invocation invocation) => super.noSuchMethod(invocation);
}

Future<Database> _openInMemoryDeckDb() async {
  sqfliteFfiInit();
  final db = await databaseFactoryFfi.openDatabase(inMemoryDatabasePath);
  final sampleDeck = Deck(id: 'd', name: 'Sample', sourceLanguage: 'en');
  final sampleCard =
      Flashcard(id: 'c', deckId: 'd', front: 'front', back: 'back');
  final sampleQueue = SyncQueueItem(
    id: 'q',
    entityType: 'deck',
    entityId: 'd',
    operation: 'CREATE',
  );
  for (final entry in {
    AppConstants.tableDecks: sampleDeck.toMap(),
    AppConstants.tableFlashcards: sampleCard.toMap(),
    'sync_queue': sampleQueue.toMap(),
    AppConstants.tableImportedDeckLinks: {'id': '', 'local_deck_id': ''},
  }.entries) {
    await db.execute(
      'CREATE TABLE ${entry.key} (${entry.value.keys.map((key) => '$key ${key == 'id' ? 'TEXT PRIMARY KEY' : ''}').join(',')})',
    );
  }
  return db;
}

class FailingCardRepository extends FlashcardRepository {
  @override
  Future<void> createFlashcard(Flashcard card) async =>
      throw StateError('write failed');
  @override
  Future<void> updateFlashcard(Flashcard card) async =>
      throw StateError('write failed');
  @override
  Future<void> deleteFlashcard(String id) async =>
      throw StateError('write failed');
}

void main() {
  TestWidgetsFlutterBinding.ensureInitialized();
  dotenv.testLoad(fileInput: '');
  late Directory sandbox;
  setUp(() async {
    sandbox = await Directory.systemTemp.createTemp('vocabflip-image-safety-');
    TestDefaultBinaryMessengerBinding.instance.defaultBinaryMessenger
        .setMockMethodCallHandler(
            const MethodChannel('plugins.flutter.io/path_provider'),
            (_) async => sandbox.path);
  });
  tearDown(() async {
    await sandbox.delete(recursive: true);
    TestDefaultBinaryMessengerBinding.instance.defaultBinaryMessenger
        .setMockMethodCallHandler(
            const MethodChannel('plugins.flutter.io/path_provider'), null);
  });

  test('failed card mutations surface failure and retain provider data',
      () async {
    final card = Flashcard(deckId: 'deck', front: 'hello', back: 'xin chao');
    final provider = FlashcardProvider(repository: FailingCardRepository());
    provider.setFlashcards([card]);
    for (final write in [
      () => provider.createFlashcard(card),
      () => provider.updateFlashcard(card),
      () => provider.deleteFlashcard(card.id),
    ]) {
      await expectLater(write(), throwsStateError);
      expect(provider.flashcards.single.id, card.id);
      expect(provider.error, contains('write failed'));
    }
  });

  test('delete only removes managed images, never an external sentinel',
      () async {
    final outside =
        await File(p.join(sandbox.path, 'sentinel.jpg')).writeAsString('keep');
    final ownedDir =
        await Directory(p.join(sandbox.path, 'flashcard_images')).create();
    final owned =
        await File(p.join(ownedDir.path, 'owned.jpg')).writeAsString('image');
    expect(await ImageService().deleteImage(outside.path), isFalse);
    expect(await outside.readAsString(), 'keep');
    expect(await ImageService().deleteImage(owned.path), isTrue);
    expect(await owned.exists(), isFalse);
  });

  test('delete rejects linked image directories pointing outside app storage',
      () async {
    final outside = await Directory(p.join(sandbox.path, 'outside')).create();
    final sentinel =
        await File(p.join(outside.path, 'sentinel.jpg')).writeAsString('keep');
    final link = await Link(p.join(sandbox.path, 'flashcard_images'))
        .create(outside.path);
    expect(await ImageService().deleteImage(p.join(link.path, 'sentinel.jpg')),
        isFalse);
    expect(await sentinel.readAsString(), 'keep');
    await link.delete();
  });

  test('delete rejects an image symlink and traversal out of managed storage',
      () async {
    final ownedDir =
        await Directory(p.join(sandbox.path, 'flashcard_images')).create();
    final sentinel =
        await File(p.join(sandbox.path, 'sentinel.jpg')).writeAsString('keep');
    final link = await Link(p.join(ownedDir.path, 'linked.jpg'))
        .create(sentinel.path);
    expect(await ImageService().deleteImage(link.path), isFalse);
    expect(await ImageService().deleteImage(
        p.join(ownedDir.path, '..', 'sentinel.jpg')), isFalse);
    expect(await sentinel.readAsString(), 'keep');
    expect(await link.exists(), isTrue);
    await link.delete();
  });

  test('XLSX rejects local image paths on both new and existing cards',
      () async {
    final excel = Excel.createExcel();
    final sheet = excel['Sheet1'];
    sheet.appendRow(['Word', 'Phonetic', 'Meaning', 'Image URL']
        .map(TextCellValue.new)
        .toList());
    for (final word in ['new', 'existing']) {
      sheet.appendRow([
        word,
        '',
        'meaning',
        p.join(sandbox.path, 'sentinel.jpg')
      ].map(TextCellValue.new).toList());
    }
    sheet.appendRow(['remote', '', 'meaning', 'https://example.org/image.jpg']
        .map(TextCellValue.new)
        .toList());
    final file = await File(p.join(sandbox.path, 'import.xlsx'))
        .writeAsBytes(excel.encode()!);
    final result = await ExcelService().importExcel(
        file.path,
        Deck(
            id: 'deck',
            name: 'Deck',
            sourceLanguage: 'en',
            targetLanguage: 'vi'),
        [Flashcard(deckId: 'deck', front: 'existing', back: 'old')]);
    expect(result!.newCards.map((c) => c.front), ['remote']);
    expect(result.updatedCards, isEmpty);
    expect(result.errors.length, 2);
  });

  test('deleteDeck cleans up orphaned app-owned images after commit and preserves referenced ones',
      () async {
    final db = await _openInMemoryDeckDb();
    addTearDown(() async {
      AlphaAuthSession().clear();
      await db.close();
    });
    AlphaAuthSession().setUser(userId: 'user-img');

    final ownedDir =
        await Directory(p.join(sandbox.path, 'flashcard_images')).create();
    final orphanDeckImg = await File(p.join(ownedDir.path, 'orphan_deck.jpg'))
        .writeAsString('orphan-deck');
    final orphanCardImg = await File(p.join(ownedDir.path, 'orphan_card.jpg'))
        .writeAsString('orphan-card');
    final sharedCardImg = await File(p.join(ownedDir.path, 'shared_card.jpg'))
        .writeAsString('shared');
    final keepDeckImg = await File(p.join(ownedDir.path, 'keep_deck.jpg'))
        .writeAsString('keep-deck');
    final keepBackImg = await File(p.join(ownedDir.path, 'keep_back.jpg'))
        .writeAsString('keep-back');

    final tracker = _TrackingImageService();
    final repo = DeckRepository(
      syncQueueDao: SyncQueueDao(database: db),
      imageService: tracker,
    );

    final deletedDeck = Deck(
      id: 'deck-del',
      name: 'To Delete',
      sourceLanguage: 'en',
      imagePath: orphanDeckImg.path,
    );
    final keptDeck = Deck(
      id: 'deck-keep',
      name: 'To Keep',
      sourceLanguage: 'en',
      imagePath: keepDeckImg.path,
    );
    await repo.saveImportedDeck(
      deletedDeck,
      [
        Flashcard(
          id: 'c-del-1',
          deckId: 'deck-del',
          front: 'bye',
          back: 'tam biet',
          frontImageUrl: orphanCardImg.path,
          backImageUrl: sharedCardImg.path,
        ),
      ],
      ownerUserId: 'user-img',
    );
    await repo.saveImportedDeck(
      keptDeck,
      [
        Flashcard(
          id: 'c-keep-1',
          deckId: 'deck-keep',
          front: 'stay',
          back: 'o lai',
          frontImageUrl: sharedCardImg.path,
          backImageUrl: keepBackImg.path,
        ),
      ],
      ownerUserId: 'user-img',
    );

    await repo.deleteDeck('deck-del');

    expect(tracker.cleanupCalls.length, 1);
    expect(await orphanDeckImg.exists(), isFalse);
    expect(await orphanCardImg.exists(), isFalse);
    expect(await sharedCardImg.exists(), isTrue);
    expect(await keepDeckImg.exists(), isTrue);
    expect(await keepBackImg.exists(), isTrue);
  });

  test('deleteDeck does not clean up images if the SQLite transaction fails',
      () async {
    final db = await _openInMemoryDeckDb();
    addTearDown(() async {
      AlphaAuthSession().clear();
      await db.close();
    });
    AlphaAuthSession().setUser(userId: 'user-fail');

    final ownedDir =
        await Directory(p.join(sandbox.path, 'flashcard_images')).create();
    final deckImg = await File(p.join(ownedDir.path, 'still_needed.jpg'))
        .writeAsString('must-survive');

    final tracker = _TrackingImageService();
    final repo = DeckRepository(
      syncQueueDao: SyncQueueDao(database: db),
      imageService: tracker,
    );

    await repo.saveImportedDeck(
      Deck(
        id: 'deck-fail',
        name: 'Protected',
        sourceLanguage: 'en',
        imagePath: deckImg.path,
      ),
      [
        Flashcard(
          id: 'c-fail',
          deckId: 'deck-fail',
          front: 'stay',
          back: 'giu',
        ),
      ],
      ownerUserId: 'user-fail',
    );

    await db.execute(
      "CREATE TRIGGER fail_delete_queue BEFORE INSERT ON sync_queue WHEN NEW.operation = 'DELETE' BEGIN SELECT RAISE(ABORT, 'delete queue aborted'); END",
    );

    await expectLater(repo.deleteDeck('deck-fail'), throwsA(anything));
    expect(tracker.cleanupCalls, isEmpty);
    expect(await deckImg.exists(), isTrue);
    expect(
      (await db.query(AppConstants.tableDecks,
              where: 'id = ?', whereArgs: ['deck-fail']))
          .length,
      1,
    );
  });

  test('deleteDeck succeeds even if post-commit image cleanup throws', () async {
    final db = await _openInMemoryDeckDb();
    addTearDown(() async {
      AlphaAuthSession().clear();
      await db.close();
    });
    AlphaAuthSession().setUser(userId: 'user-best-effort');

    final tracker = _TrackingImageService(throwOnCleanup: true);
    final repo = DeckRepository(
      syncQueueDao: SyncQueueDao(database: db),
      imageService: tracker,
    );

    await repo.saveImportedDeck(
      Deck(id: 'deck-ok', name: 'OK', sourceLanguage: 'en'),
      const [],
      ownerUserId: 'user-best-effort',
    );

    await repo.deleteDeck('deck-ok');
    expect(tracker.cleanupCalls.length, 1);
    expect(
      await db.query(AppConstants.tableDecks,
          where: 'id = ?', whereArgs: ['deck-ok']),
      isEmpty,
    );
  });
}
