import 'package:flutter_dotenv/flutter_dotenv.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:vocabflip/data/auth/alpha_auth_session.dart';
import 'package:vocabflip/data/local/database/deck_dao.dart';
import 'package:vocabflip/data/local/database/flashcard_dao.dart';
import 'package:vocabflip/data/models/deck.dart';
import 'package:vocabflip/data/models/flashcard.dart';
import 'package:vocabflip/data/models/imported_deck_link.dart';
import 'package:vocabflip/data/models/public_deck.dart';
import 'package:vocabflip/data/models/public_flashcard.dart';
import 'package:vocabflip/data/remote/mongo/mongo_public_library_service.dart';
import 'package:vocabflip/data/remote/mongo/mongo_sync_service.dart';
import 'package:vocabflip/data/repositories/deck_repository.dart';
import 'package:vocabflip/data/repositories/flashcard_repository.dart';
import 'package:vocabflip/data/repositories/public_library_repository.dart';

class _FakePublicLibraryService extends MongoPublicLibraryService {
  PublicDeck? deck;
  List<PublicFlashcard> cards = [];
  int downloadIncrements = 0;

  @override
  Future<PublicDeck?> getDeck(String deckId) async => deck;

  @override
  Future<List<PublicFlashcard>> getFlashcards(String publicDeckId,
      {int? limit}) async {
    return limit == null ? cards : cards.take(limit).toList();
  }

  @override
  Future<void> incrementDownloadCount(String deckId) async {
    downloadIncrements++;
  }
}

class _FakeSyncService extends MongoSyncService {
  ImportedDeckLink? link;
  int? updatedVersion;
  String? recordedPublicDeckId;
  String? recordedLocalDeckId;

  @override
  Future<ImportedDeckLink?> getImportLink(String localDeckId) async => link;

  @override
  Future<void> updateImportLink({
    required String linkId,
    required int newVersion,
  }) async {
    updatedVersion = newVersion;
  }

  @override
  Future<ImportedDeckLink> recordImport({
    required String publicDeckId,
    required String localDeckId,
    required int importedVersion,
  }) async {
    recordedPublicDeckId = publicDeckId;
    recordedLocalDeckId = localDeckId;
    return ImportedDeckLink(
      id: 'link-new',
      publicDeckId: publicDeckId,
      localDeckId: localDeckId,
      userId: 'user-1',
      importedVersion: importedVersion,
    );
  }
}

class _MemoryDeckDao extends DeckDao {
  final Map<String, Deck> decks;
  _MemoryDeckDao(List<Deck> initial)
      : decks = {for (final d in initial) d.id: d};

  @override
  Future<Deck?> getById(String id) async => decks[id];

  @override
  Future<List<Deck>> getAll() async => decks.values.toList();
}

class _MemoryFlashcardDao extends FlashcardDao {
  final Map<String, Flashcard> cards;
  _MemoryFlashcardDao(List<Flashcard> initial)
      : cards = {for (final c in initial) c.id: c};

  @override
  Future<List<Flashcard>> getByDeckId(String deckId) async =>
      cards.values.where((c) => c.deckId == deckId).toList();
}

class _MemoryDeckRepository extends DeckRepository {
  final _MemoryDeckDao dao;
  final _MemoryFlashcardDao cardDao;
  Deck? lastUpdatedDeck;
  List<Flashcard> lastImportedCards = [];

  _MemoryDeckRepository(this.dao, this.cardDao);

  @override
  Future<void> updateDeck(Deck deck) async {
    dao.decks[deck.id] = deck;
    lastUpdatedDeck = deck;
  }

  @override
  Future<void> saveImportedDeck(
    Deck deck,
    List<Flashcard> flashcards, {
    required String? ownerUserId,
    bool overwrite = false,
  }) async {
    dao.decks[deck.id] = deck;
    lastImportedCards = List<Flashcard>.from(flashcards);
    for (final c in flashcards) {
      cardDao.cards[c.id] = c;
    }
  }
}

class _MemoryFlashcardRepository extends FlashcardRepository {
  final _MemoryFlashcardDao dao;
  final List<Flashcard> updated = [];
  final List<Flashcard> created = [];

  _MemoryFlashcardRepository(this.dao);

  @override
  Future<void> updateFlashcard(Flashcard flashcard) async {
    dao.cards[flashcard.id] = flashcard;
    updated.add(flashcard);
  }

  @override
  Future<void> createFlashcard(Flashcard flashcard) async {
    dao.cards[flashcard.id] = flashcard;
    created.add(flashcard);
  }
}

void main() {
  setUp(() {
    dotenv.testLoad(fileInput: '');
    AlphaAuthSession().setUser(userId: 'user-1');
  });

  tearDown(() {
    AlphaAuthSession().clear();
  });

  PublicDeck makePublicDeck({int version = 2}) => PublicDeck(
        id: 'pub-deck-1',
        originalLocalId: 'orig-1',
        authorId: 'author-1',
        authorName: 'Author',
        name: 'Homographs v$version',
        sourceLanguage: 'en',
        targetLanguage: 'vi',
        categoryId: 'general',
        version: version,
      );

  ImportedDeckLink makeLink(String localDeckId, {int importedVersion = 1}) =>
      ImportedDeckLink(
        id: 'link-1',
        publicDeckId: 'pub-deck-1',
        localDeckId: localDeckId,
        userId: 'user-1',
        importedVersion: importedVersion,
      );

  test('importDeck stamps sourceCardId on every imported local flashcard',
      () async {
    final libraryService = _FakePublicLibraryService()
      ..deck = makePublicDeck(version: 1)
      ..cards = [
        PublicFlashcard(
          id: 'pub-bank-finance',
          publicDeckId: 'pub-deck-1',
          front: 'bank',
          back: 'ngân hàng',
        ),
        PublicFlashcard(
          id: 'pub-bank-river',
          publicDeckId: 'pub-deck-1',
          front: 'bank',
          back: 'bờ sông',
        ),
      ];
    final syncService = _FakeSyncService();
    final deckDao = _MemoryDeckDao([]);
    final cardDao = _MemoryFlashcardDao([]);
    final deckRepo = _MemoryDeckRepository(deckDao, cardDao);
    final cardRepo = _MemoryFlashcardRepository(cardDao);

    final repo = PublicLibraryRepository(
      libraryService: libraryService,
      syncService: syncService,
      deckDao: deckDao,
      flashcardDao: cardDao,
      deckRepository: deckRepo,
      flashcardRepository: cardRepo,
    );

    await repo.importDeck('pub-deck-1');

    expect(deckRepo.lastImportedCards, hasLength(2));
    expect(
      deckRepo.lastImportedCards.map((c) => c.sourceCardId).toList(),
      ['pub-bank-finance', 'pub-bank-river'],
    );
  });

  test(
      'syncDeck updates two homographs with distinct sourceCardId independently while preserving separate FSRS state',
      () async {
    final localDeck = Deck(
      id: 'local-deck-1',
      name: 'Homographs v1',
      sourceLanguage: 'en',
      linkedPublicDeckId: 'pub-deck-1',
      linkedVersion: 1,
      wasImported: true,
    );
    final reviewDate1 = DateTime.utc(2026, 12, 25);
    final reviewDate2 = DateTime.utc(2026, 12, 19);

    final card1 = Flashcard(
      id: 'local-1',
      deckId: localDeck.id,
      sourceCardId: 'pub-bank-finance',
      front: 'bank',
      back: 'ngân hàng (cũ)',
      repetitions: 6,
      interval: 21,
      lapses: 0,
      stability: 22.4,
      difficulty: 3.5,
      fsrsState: 1,
      nextReviewDate: reviewDate1,
    );
    final card2 = Flashcard(
      id: 'local-2',
      deckId: localDeck.id,
      sourceCardId: 'pub-bank-river',
      front: 'bank',
      back: 'bờ sông (cũ)',
      repetitions: 1,
      interval: 1,
      lapses: 2,
      stability: 1.8,
      difficulty: 7.9,
      fsrsState: 2,
      fsrsStep: 0,
      nextReviewDate: reviewDate2,
    );

    final libraryService = _FakePublicLibraryService()
      ..deck = makePublicDeck(version: 2)
      ..cards = [
        PublicFlashcard(
          id: 'pub-bank-finance',
          publicDeckId: 'pub-deck-1',
          front: 'bank',
          back: 'ngân hàng (mới)',
          example: 'Deposit money at the bank.',
        ),
        PublicFlashcard(
          id: 'pub-bank-river',
          publicDeckId: 'pub-deck-1',
          front: 'bank',
          back: 'bờ sông (mới)',
          example: 'Sit on the river bank.',
        ),
      ];
    final syncService = _FakeSyncService()..link = makeLink(localDeck.id);
    final deckDao = _MemoryDeckDao([localDeck]);
    final cardDao = _MemoryFlashcardDao([card1, card2]);
    final deckRepo = _MemoryDeckRepository(deckDao, cardDao);
    final cardRepo = _MemoryFlashcardRepository(cardDao);

    final repo = PublicLibraryRepository(
      libraryService: libraryService,
      syncService: syncService,
      deckDao: deckDao,
      flashcardDao: cardDao,
      deckRepository: deckRepo,
      flashcardRepository: cardRepo,
    );

    await repo.syncDeck(localDeck.id);

    expect(cardRepo.updated, hasLength(2));
    expect(cardRepo.created, isEmpty);

    final updated1 = cardDao.cards['local-1']!;
    final updated2 = cardDao.cards['local-2']!;

    expect(updated1.sourceCardId, 'pub-bank-finance');
    expect(updated1.back, 'ngân hàng (mới)');
    expect(updated1.example, 'Deposit money at the bank.');
    expect(updated1.repetitions, 6);
    expect(updated1.interval, 21);
    expect(updated1.stability, 22.4);
    expect(updated1.difficulty, 3.5);
    expect(updated1.fsrsState, 1);
    expect(updated1.nextReviewDate, reviewDate1);

    expect(updated2.sourceCardId, 'pub-bank-river');
    expect(updated2.back, 'bờ sông (mới)');
    expect(updated2.example, 'Sit on the river bank.');
    expect(updated2.repetitions, 1);
    expect(updated2.interval, 1);
    expect(updated2.lapses, 2);
    expect(updated2.stability, 1.8);
    expect(updated2.difficulty, 7.9);
    expect(updated2.fsrsState, 2);
    expect(updated2.fsrsStep, 0);
    expect(updated2.nextReviewDate, reviewDate2);
  });

  test(
      'syncDeck matches unambiguous legacy card without sourceCardId and backfills sourceCardId',
      () async {
    final localDeck = Deck(
      id: 'local-deck-2',
      name: 'Legacy Deck',
      sourceLanguage: 'en',
      linkedPublicDeckId: 'pub-deck-1',
      linkedVersion: 1,
      wasImported: true,
    );
    final legacyCard = Flashcard(
      id: 'legacy-1',
      deckId: localDeck.id,
      front: '  Apple ',
      back: 'quả táo (cũ)',
      repetitions: 4,
      interval: 12,
      stability: 12.5,
      difficulty: 4.2,
      fsrsState: 1,
    );

    final libraryService = _FakePublicLibraryService()
      ..deck = makePublicDeck(version: 2)
      ..cards = [
        PublicFlashcard(
          id: 'pub-apple-1',
          publicDeckId: 'pub-deck-1',
          front: 'apple',
          back: 'quả táo (mới)',
        ),
        PublicFlashcard(
          id: 'pub-orange-1',
          publicDeckId: 'pub-deck-1',
          front: 'orange',
          back: 'quả cam',
        ),
      ];
    final syncService = _FakeSyncService()..link = makeLink(localDeck.id);
    final deckDao = _MemoryDeckDao([localDeck]);
    final cardDao = _MemoryFlashcardDao([legacyCard]);
    final deckRepo = _MemoryDeckRepository(deckDao, cardDao);
    final cardRepo = _MemoryFlashcardRepository(cardDao);

    final repo = PublicLibraryRepository(
      libraryService: libraryService,
      syncService: syncService,
      deckDao: deckDao,
      flashcardDao: cardDao,
      deckRepository: deckRepo,
      flashcardRepository: cardRepo,
    );

    await repo.syncDeck(localDeck.id);

    expect(cardRepo.updated, hasLength(1));
    expect(cardRepo.created, hasLength(1));

    final updated = cardDao.cards['legacy-1']!;
    expect(updated.sourceCardId, 'pub-apple-1');
    expect(updated.front, 'apple');
    expect(updated.back, 'quả táo (mới)');
    expect(updated.repetitions, 4);
    expect(updated.stability, 12.5);

    expect(cardRepo.created.single.sourceCardId, 'pub-orange-1');
    expect(cardRepo.created.single.front, 'orange');
  });

  test(
      'syncDeck leaves ambiguous legacy homographs untouched without overwriting FSRS progress',
      () async {
    final localDeck = Deck(
      id: 'local-deck-3',
      name: 'Ambiguous Legacy Deck',
      sourceLanguage: 'en',
      linkedPublicDeckId: 'pub-deck-1',
      linkedVersion: 1,
      wasImported: true,
    );
    final legacyBank1 = Flashcard(
      id: 'legacy-bank-1',
      deckId: localDeck.id,
      front: 'bank',
      back: 'ngân hàng',
      repetitions: 5,
      interval: 15,
      stability: 16.0,
      difficulty: 4.0,
      fsrsState: 1,
    );
    final legacyBank2 = Flashcard(
      id: 'legacy-bank-2',
      deckId: localDeck.id,
      front: 'Bank ',
      back: 'bờ sông',
      repetitions: 2,
      interval: 3,
      stability: 3.1,
      difficulty: 6.5,
      fsrsState: 1,
    );
    final legacyLead = Flashcard(
      id: 'legacy-lead-1',
      deckId: localDeck.id,
      front: 'lead',
      back: 'chì',
      repetitions: 3,
      interval: 7,
      stability: 7.4,
      difficulty: 5.1,
      fsrsState: 1,
    );

    final libraryService = _FakePublicLibraryService()
      ..deck = makePublicDeck(version: 2)
      ..cards = [
        // 2 local 'bank' vs 2 public 'bank' -> ambiguous
        PublicFlashcard(
          id: 'pub-bank-1',
          publicDeckId: 'pub-deck-1',
          front: 'bank',
          back: 'ngân hàng (updated)',
        ),
        PublicFlashcard(
          id: 'pub-bank-2',
          publicDeckId: 'pub-deck-1',
          front: 'bank',
          back: 'bờ sông (updated)',
        ),
        // 1 local 'lead' vs 2 public 'lead' -> ambiguous
        PublicFlashcard(
          id: 'pub-lead-1',
          publicDeckId: 'pub-deck-1',
          front: 'lead',
          back: 'chì (updated)',
        ),
        PublicFlashcard(
          id: 'pub-lead-2',
          publicDeckId: 'pub-deck-1',
          front: 'lead',
          back: 'dẫn dắt',
        ),
      ];
    final syncService = _FakeSyncService()..link = makeLink(localDeck.id);
    final deckDao = _MemoryDeckDao([localDeck]);
    final cardDao = _MemoryFlashcardDao([legacyBank1, legacyBank2, legacyLead]);
    final deckRepo = _MemoryDeckRepository(deckDao, cardDao);
    final cardRepo = _MemoryFlashcardRepository(cardDao);

    final repo = PublicLibraryRepository(
      libraryService: libraryService,
      syncService: syncService,
      deckDao: deckDao,
      flashcardDao: cardDao,
      deckRepository: deckRepo,
      flashcardRepository: cardRepo,
    );

    await repo.syncDeck(localDeck.id);

    // Zero overwrites on any ambiguous legacy card
    expect(cardRepo.updated, isEmpty);
    expect(cardRepo.created, isEmpty);

    expect(cardDao.cards['legacy-bank-1']!.back, 'ngân hàng');
    expect(cardDao.cards['legacy-bank-1']!.sourceCardId, isNull);
    expect(cardDao.cards['legacy-bank-1']!.stability, 16.0);

    expect(cardDao.cards['legacy-bank-2']!.back, 'bờ sông');
    expect(cardDao.cards['legacy-bank-2']!.sourceCardId, isNull);
    expect(cardDao.cards['legacy-bank-2']!.stability, 3.1);

    expect(cardDao.cards['legacy-lead-1']!.back, 'chì');
    expect(cardDao.cards['legacy-lead-1']!.sourceCardId, isNull);
    expect(cardDao.cards['legacy-lead-1']!.stability, 7.4);
  });

  test('re-anchors cards with stale sourceCardId when backend regenerates IDs without duplicating',
      () async {
    final localDeck = Deck(
      id: 'local-deck-regen',
      name: 'Regen Test',
      sourceLanguage: 'en',
      linkedPublicDeckId: 'pub-deck-1',
      linkedVersion: 1,
      wasImported: true,
    );
    final uniqueCard = Flashcard(
      id: 'local-u1',
      deckId: localDeck.id,
      sourceCardId: 'old-mongo-id-1',
      front: 'apple',
      back: 'táo cũ',
      repetitions: 4,
      interval: 10,
      stability: 12.0,
      difficulty: 4.2,
      fsrsState: 1,
    );
    final homograph1 = Flashcard(
      id: 'local-h1',
      deckId: localDeck.id,
      sourceCardId: 'old-mongo-id-2',
      front: 'bank',
      back: 'ngân hàng',
      repetitions: 2,
      stability: 3.0,
    );
    final homograph2 = Flashcard(
      id: 'local-h2',
      deckId: localDeck.id,
      sourceCardId: 'old-mongo-id-3',
      front: 'bank',
      back: 'bờ sông',
      repetitions: 1,
      stability: 1.5,
    );

    final libraryService = _FakePublicLibraryService()
      ..deck = makePublicDeck(version: 2)
      ..cards = [
        PublicFlashcard(
          id: 'regen-mongo-id-1',
          publicDeckId: 'pub-deck-1',
          front: 'apple',
          back: 'táo mới',
        ),
        PublicFlashcard(
          id: 'regen-mongo-id-2',
          publicDeckId: 'pub-deck-1',
          front: 'bank',
          back: 'ngân hàng (mới)',
        ),
        PublicFlashcard(
          id: 'regen-mongo-id-3',
          publicDeckId: 'pub-deck-1',
          front: 'bank',
          back: 'bờ sông (mới)',
        ),
      ];
    final syncService = _FakeSyncService()..link = makeLink(localDeck.id);
    final deckDao = _MemoryDeckDao([localDeck]);
    final cardDao = _MemoryFlashcardDao([uniqueCard, homograph1, homograph2]);
    final deckRepo = _MemoryDeckRepository(deckDao, cardDao);
    final cardRepo = _MemoryFlashcardRepository(cardDao);

    final repo = PublicLibraryRepository(
      libraryService: libraryService,
      syncService: syncService,
      deckDao: deckDao,
      flashcardDao: cardDao,
      deckRepository: deckRepo,
      flashcardRepository: cardRepo,
    );

    await repo.syncDeck(localDeck.id);

    // Zero duplicate cards created
    expect(cardRepo.created, isEmpty);
    expect(cardDao.cards.length, 3);
    // Unique card updated in place with refreshed sourceCardId and preserved FSRS
    expect(cardDao.cards['local-u1']!.back, 'táo mới');
    expect(cardDao.cards['local-u1']!.sourceCardId, 'regen-mongo-id-1');
    expect(cardDao.cards['local-u1']!.stability, 12.0);
    // Ambiguous homographs left untouched (not duplicated)
    expect(cardDao.cards['local-h1']!.back, 'ngân hàng');
    expect(cardDao.cards['local-h2']!.back, 'bờ sông');
  });
}
