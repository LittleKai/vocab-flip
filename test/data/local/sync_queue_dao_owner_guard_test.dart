import 'dart:convert';
import 'package:flutter_dotenv/flutter_dotenv.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:sqflite_common_ffi/sqflite_ffi.dart';
import 'package:vocabflip/core/constants/app_constants.dart';
import 'package:vocabflip/data/auth/alpha_auth_session.dart';
import 'package:vocabflip/data/local/daos/sync_queue_dao.dart';
import 'package:vocabflip/data/models/deck.dart';
import 'package:vocabflip/data/models/flashcard.dart';
import 'package:vocabflip/data/models/sync_queue_item.dart';
import 'package:vocabflip/data/repositories/deck_repository.dart';
import 'package:vocabflip/data/repositories/flashcard_repository.dart';

void main() {
  late Database db;
  late SyncQueueDao queue;
  late DeckRepository decks;
  late FlashcardRepository cards;

  final deck = Deck(id: 'deck-1', name: 'Account A Deck', sourceLanguage: 'en');
  final card = Flashcard(
    id: 'card-1',
    deckId: 'deck-1',
    front: 'hello',
    back: 'xin chao',
  );

  setUp(() async {
    dotenv.testLoad(fileInput: 'API_URL=https://example.test/api');
    sqfliteFfiInit();
    db = await databaseFactoryFfi.openDatabase(inMemoryDatabasePath);
    for (final entry in {
      AppConstants.tableDecks: deck.toMap(),
      AppConstants.tableFlashcards: card.toMap(),
      'sync_queue': SyncQueueItem(
        id: 'fixture',
        entityType: 'deck',
        entityId: 'deck-1',
        operation: 'CREATE',
      ).toMap(),
      AppConstants.tableImportedDeckLinks: {'id': '', 'local_deck_id': ''},
    }.entries) {
      await db.execute(
        'CREATE TABLE ${entry.key} (${entry.value.keys.map((key) => '$key ${key == 'id' ? 'TEXT PRIMARY KEY' : ''}').join(',')})',
      );
    }
    queue = SyncQueueDao(database: db);
    decks = DeckRepository(syncQueueDao: queue);
    cards = FlashcardRepository(syncQueueDao: queue);
    AlphaAuthSession().setUser(userId: 'A');
  });

  tearDown(() async {
    AlphaAuthSession().clear();
    await db.close();
  });

  test('Account B cannot mutate or delete Account A deck before mutate runs',
      () async {
    await decks.saveImportedDeck(deck, [card], ownerUserId: 'A');
    for (final item in await queue.getPendingItems()) {
      await queue.delete(item.id);
    }

    AlphaAuthSession().setUser(userId: 'B');

    var mutateCalled = false;
    await expectLater(
      queue.writeEntities(
        [
          SyncQueueItem(
            id: 'b-edit-deck',
            entityType: 'deck',
            entityId: deck.id,
            operation: 'UPDATE',
            payload: jsonEncode(deck.copyWith(name: 'Hijacked').toMap()),
          ),
        ],
        (txn) async {
          mutateCalled = true;
          await txn.update(
            AppConstants.tableDecks,
            deck.copyWith(name: 'Hijacked').toMap(),
            where: 'id = ?',
            whereArgs: [deck.id],
          );
        },
        ownerUserId: 'B',
      ),
      throwsA(
        isA<CrossAccountMutationException>()
            .having((e) => e.expectedOwnerUserId, 'expectedOwnerUserId', 'A')
            .having((e) => e.actualOwnerUserId, 'actualOwnerUserId', 'B'),
      ),
    );
    expect(mutateCalled, isFalse);

    await expectLater(
      decks.updateDeck(deck.copyWith(name: 'Hijacked')),
      throwsA(isA<CrossAccountMutationException>()),
    );
    await expectLater(
      decks.deleteDeck(deck.id),
      throwsA(isA<CrossAccountMutationException>()),
    );
    await expectLater(
      cards.updateFlashcard(card.copyWith(front: 'Hijacked')),
      throwsA(isA<CrossAccountMutationException>()),
    );
    await expectLater(
      cards.deleteFlashcard(card.id),
      throwsA(isA<CrossAccountMutationException>()),
    );
    await expectLater(
      cards.createFlashcard(
        Flashcard(id: 'card-b', deckId: deck.id, front: 'sneak', back: 'in'),
      ),
      throwsA(isA<CrossAccountMutationException>()),
    );

    // Local SQLite data remains intact for Account A
    final storedDeck = (await db.query(AppConstants.tableDecks)).single;
    expect(storedDeck['name'], 'Account A Deck');
    final storedCards = await db.query(AppConstants.tableFlashcards);
    expect(storedCards.length, 1);
    expect(storedCards.single['front'], 'hello');
  });

  test('Guest session cannot mutate Account A owned deck', () async {
    await decks.createDeck(deck);
    AlphaAuthSession().clear();

    await expectLater(
      decks.updateDeck(deck.copyWith(name: 'Guest overwrite')),
      throwsA(
        isA<CrossAccountMutationException>()
            .having((e) => e.expectedOwnerUserId, 'expectedOwnerUserId', 'A')
            .having((e) => e.actualOwnerUserId, 'actualOwnerUserId', isNull),
      ),
    );
    expect((await db.query(AppConstants.tableDecks)).single['name'],
        'Account A Deck');
  });

  test(
      'Legacy/guest entity (owner == null or no marker) keeps backwards-compatible behavior',
      () async {
    AlphaAuthSession().clear();
    await decks.saveImportedDeck(deck, [card], ownerUserId: null);

    // Authenticated Account B editing a guest/legacy deck is still allowed locally
    // and keeps the queue item quarantined with owner == null.
    AlphaAuthSession().setUser(userId: 'B');
    await decks.updateDeck(deck.copyWith(name: 'Edited locally'));

    expect((await db.query(AppConstants.tableDecks)).single['name'],
        'Edited locally');
    expect(await queue.getPendingItems(), isEmpty);

    // Entity with no OWNER marker at all also stays allowed locally.
    final unownedDeck = Deck(id: 'legacy-deck', name: 'Old', sourceLanguage: 'en');
    await db.insert(AppConstants.tableDecks, unownedDeck.toMap());
    await decks.updateDeck(unownedDeck.copyWith(name: 'Old updated'));
    final updated = (await db.query(
      AppConstants.tableDecks,
      where: 'id = ?',
      whereArgs: ['legacy-deck'],
    ))
        .single;
    expect(updated['name'], 'Old updated');
    expect(await queue.getPendingItems(), isEmpty);
  });

  test('quarantine, counts, retry, and discard lifecycle preserves OWNER marker',
      () async {
    await decks.createDeck(deck);
    final pendingBefore = await queue.getPendingItems();
    expect(pendingBefore.length, 1);
    final itemId = pendingBefore.single.id;
    expect(await queue.getPendingCount(), 1);
    expect(await queue.getQuarantinedCount(), 0);

    await queue.markQuarantined(itemId, 'HTTP 400: Invalid payload');

    expect(await queue.getPendingItems(), isEmpty);
    expect(await queue.getPendingCount(), 0);
    expect(await queue.getQuarantinedCount(), 1);

    final quarantined = await queue.getQuarantinedItems();
    expect(quarantined.length, 1);
    expect(quarantined.single.id, itemId);
    expect(SyncQueueDao.isQuarantined(quarantined.single), isTrue);
    expect(SyncQueueDao.quarantineError(quarantined.single),
        'HTTP 400: Invalid payload');
    expect(SyncQueueDao.quarantineFailedAt(quarantined.single), isNotNull);
    expect(SyncQueueDao.quarantineRetryCount(quarantined.single), 1);

    // Another account cannot see Account A's quarantined items
    AlphaAuthSession().setUser(userId: 'B');
    expect(await queue.getQuarantinedItems(), isEmpty);
    expect(await queue.getQuarantinedCount(), 0);

    // Retry clears quarantine flags and returns item to pending queue
    AlphaAuthSession().setUser(userId: 'A');
    await queue.retryQuarantinedItem(itemId);
    expect(await queue.getQuarantinedCount(), 0);
    expect(await queue.getPendingCount(), 1);
    final retried = (await queue.getPendingItems()).single;
    expect(SyncQueueDao.isQuarantined(retried), isFalse);
    expect(SyncQueueDao.quarantineError(retried), isNull);
    expect(SyncQueueDao.quarantineRetryCount(retried), 1);

    // Re-quarantine increments retry count, discard removes row but preserves OWNER marker
    await queue.markQuarantined(itemId, 'HTTP 422: Still invalid');
    expect(
      SyncQueueDao.quarantineRetryCount((await queue.getQuarantinedItems()).single),
      2,
    );
    await queue.discardQuarantinedItem(itemId);
    expect(await queue.getQuarantinedCount(), 0);
    expect(await queue.getPendingCount(), 0);

    final markers = await db.query(
      'sync_queue',
      where: 'id = ?',
      whereArgs: ['owner:deck:${deck.id}'],
    );
    expect(markers.length, 1);
    expect(
      jsonDecode(markers.single['payload'] as String)[SyncQueueDao.ownerKey],
      'A',
    );
  });
}
