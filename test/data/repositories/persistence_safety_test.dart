import 'package:flutter_dotenv/flutter_dotenv.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:package_info_plus/package_info_plus.dart';
import 'package:shared_preferences/shared_preferences.dart';
import 'package:sqflite/sqflite.dart';
import 'package:vocabflip/data/auth/alpha_auth_session.dart';
import 'package:vocabflip/data/local/database/deck_dao.dart';
import 'package:vocabflip/data/local/database/flashcard_dao.dart';
import 'package:vocabflip/data/local/database/study_analytics_dao.dart';
import 'package:vocabflip/data/local/preferences/app_preferences.dart';
import 'package:vocabflip/data/models/deck.dart';
import 'package:vocabflip/data/models/flashcard.dart';
import 'package:vocabflip/data/models/review_log.dart';
import 'package:vocabflip/data/models/study_session.dart';
import 'package:vocabflip/data/repositories/deck_repository.dart';
import 'package:vocabflip/data/repositories/backup_repository.dart';
import 'package:vocabflip/data/services/google_drive_service.dart';

void main() {
  TestWidgetsFlutterBinding.ensureInitialized();

  setUp(() => dotenv.testLoad(fileInput: 'API_URL=https://example.test/api'));
  tearDown(() => AlphaAuthSession().clear());

  test('invalid imported card never mutates deck storage', () async {
    final dao = _DeckDao();
    final repo = DeckRepository(deckDao: dao, flashcardDao: FlashcardDao());
    await expectLater(
        repo.importDeck({
          'decks': [
            {
              'id': 'existing',
              'name': 'Replacement',
              'source_language': 'en',
              'cards': [
                {'front': 'one', 'back': 123}
              ]
            }
          ]
        }, overwrite: true),
        throwsA(anything));
    expect(dao.writes, 0);
  });

  test('invalid later replacement is rejected before any deletion/import',
      () async {
    final decks = _DeckRepository();
    final backup =
        BackupRepository(driveService: _Drive(), deckRepository: decks);
    try {
      await backup.restoreBackup('fixture',
          onConflict: () async => RestoreMode.replace);
    } catch (_) {}
    expect(decks.mutations, isEmpty);
  });

  test('card IDs duplicated across backup decks are rejected before mutation',
      () async {
    final decks = _DeckRepository();
    final backup = BackupRepository(
        driveService: _Drive(duplicateCards: true), deckRepository: decks);
    await expectLater(
        backup.restoreBackup('fixture',
            onConflict: () async => RestoreMode.replace),
        throwsA(isA<FormatException>()));
    expect(decks.mutations, isEmpty);
  });

  test('account switch while downloading backup aborts before mutation',
      () async {
    AlphaAuthSession().setUser(userId: 'A');
    final decks = _DeckRepository();
    final backup = BackupRepository(
        deckRepository: decks,
        driveService: _Drive(
          onDownload: () => AlphaAuthSession().setUser(userId: 'B'),
          decks: [
            {
              'id': 'first',
              'name': 'Valid',
              'source_language': 'en',
              'cards': []
            }
          ],
        ));
    await expectLater(
        backup.restoreBackup('fixture',
            onConflict: () async => RestoreMode.replace),
        throwsA(isA<StateError>()));
    expect(decks.mutations, isEmpty);
  });

  test('Backup v1.1 round-trip preserves review logs, sessions, and study stats',
      () async {
    PackageInfo.setMockInitialValues(
      appName: 'VocabFlip',
      packageName: 'com.vocabflip.app',
      version: '1.2.7',
      buildNumber: '23',
      buildSignature: '',
    );
    SharedPreferences.setMockInitialValues({
      'streak': 7,
      'total_study_time': 3660,
      'last_study_date': '2026-12-18',
    });
    final prefs = AppPreferences();
    await prefs.init();

    final deck = Deck(id: 'deck-1', name: 'Japanese', sourceLanguage: 'ja');
    final card = Flashcard(
      id: 'card-1',
      deckId: 'deck-1',
      front: '猫',
      back: 'cat',
    );
    final session = StudySession(
      id: 'session-1',
      deckId: 'deck-1',
      startedAt: DateTime(2026, 12, 18, 8, 0),
      endedAt: DateTime(2026, 12, 18, 8, 15),
      cardsStudied: 10,
      cardsCorrect: 9,
      cardsIncorrect: 1,
      totalTimeSeconds: 900,
    );
    final reviewLog = ReviewLog(
      id: 'log-1',
      flashcardId: 'card-1',
      sessionId: 'session-1',
      reviewedAt: DateTime(2026, 12, 18, 8, 5),
      quality: 4,
      responseTimeMs: 1200,
      easinessFactorBefore: 2.5,
      easinessFactorAfter: 2.6,
      intervalBefore: 1,
      intervalAfter: 6,
    );

    final sourceAnalytics = _FakeStudyAnalyticsDao(
      sessions: [session],
      reviewLogs: [reviewLog],
    );
    final sourceDecks = _InMemoryDeckRepository(
      decks: {'deck-1': deck},
      cardsByDeck: {'deck-1': [card]},
    );
    final sourceCardsDao = _FakeFlashcardDao({'deck-1': [card]});
    final drive = _RecordingDrive();

    final exporter = BackupRepository(
      driveService: drive,
      deckRepository: sourceDecks,
      flashcardDao: sourceCardsDao,
      studyAnalyticsDao: sourceAnalytics,
      appPreferences: prefs,
    );

    final metadata = await exporter.createBackup();
    expect(metadata.backupVersion, '1.1');
    expect(drive.lastUploaded, isNotNull);
    expect(drive.lastUploaded!['version'], '1.1');
    expect(drive.lastUploaded!['backup_version'], '1.1');
    expect((drive.lastUploaded!['study_sessions'] as List).length, 1);
    expect((drive.lastUploaded!['review_logs'] as List).length, 1);
    expect(drive.lastUploaded!['study_stats']['streak'], 7);
    expect(drive.lastUploaded!['study_stats']['totalStudyMinutes'], 61);
    expect(drive.lastUploaded!['study_stats']['lastStudyDate'], '2026-12-18');

    // Restore into fresh storage & reset prefs
    await prefs.setStreak(2);
    await prefs.setTotalStudyTime(120);
    await prefs.setLastStudyDate('2026-12-01');

    final targetDecks = _InMemoryDeckRepository();
    final targetAnalytics = _FakeStudyAnalyticsDao();
    final restorer = BackupRepository(
      driveService: drive,
      deckRepository: targetDecks,
      studyAnalyticsDao: targetAnalytics,
      appPreferences: prefs,
    );

    final result = await restorer.restoreBackup(metadata.id);
    expect(result.success, isTrue);
    expect(result.decksRestored, 1);
    expect(result.cardsRestored, 1);
    expect(targetAnalytics.insertedSessions.single.id, 'session-1');
    expect(targetAnalytics.insertedSessions.single.deckId, 'deck-1');
    expect(targetAnalytics.insertedLogs.single.id, 'log-1');
    expect(targetAnalytics.insertedLogs.single.flashcardId, 'card-1');
    expect(prefs.streak, 7);
    expect(prefs.totalStudyTime, 3660);
    expect(prefs.lastStudyDate, '2026-12-18');
  });

  test('Backup v1.0 without analytics or stats restores cleanly', () async {
    SharedPreferences.setMockInitialValues({'streak': 4});
    final prefs = AppPreferences();
    await prefs.init();

    final targetDecks = _InMemoryDeckRepository();
    final targetAnalytics = _FakeStudyAnalyticsDao();
    final drive = _Drive(
      rawPayload: {
        'backup_version': '1.0',
        'data': {
          'version': '1.0',
          'decks': [
            {
              'id': 'legacy-deck',
              'name': 'Legacy',
              'source_language': 'en',
              'cards': [
                {'id': 'legacy-card', 'front': 'hi', 'back': 'chao'}
              ],
            }
          ],
        },
      },
    );

    final backup = BackupRepository(
      driveService: drive,
      deckRepository: targetDecks,
      studyAnalyticsDao: targetAnalytics,
      appPreferences: prefs,
    );
    final result = await backup.restoreBackup('v1-backup');
    expect(result.success, isTrue);
    expect(result.decksRestored, 1);
    expect(result.cardsRestored, 1);
    expect(targetAnalytics.insertedSessions, isEmpty);
    expect(targetAnalytics.insertedLogs, isEmpty);
    expect(prefs.streak, 4);
  });

  test('Malformed v1.1 review_logs, study_sessions, or study_stats reject before any mutation',
      () async {
    final malformedPayloads = <Map<String, dynamic>>[
      {
        'version': '1.1',
        'data': {
          'decks': [
            {'id': 'd1', 'name': 'Valid', 'source_language': 'en', 'cards': []}
          ],
        },
        'study_sessions': [
          {'id': 's1', 'deck_id': 'd1', 'started_at': 'not-a-date'}
        ],
      },
      {
        'version': '1.1',
        'data': {
          'decks': [
            {'id': 'd1', 'name': 'Valid', 'source_language': 'en', 'cards': []}
          ],
        },
        'review_logs': [
          {'id': 'l1', 'flashcard_id': 123, 'session_id': 's1'}
        ],
      },
      {
        'version': '1.1',
        'data': {
          'decks': [
            {'id': 'd1', 'name': 'Valid', 'source_language': 'en', 'cards': []}
          ],
        },
        'study_stats': {'streak': -3},
      },
    ];

    for (final payload in malformedPayloads) {
      final decks = _DeckRepository();
      final analytics = _FakeStudyAnalyticsDao();
      final backup = BackupRepository(
        driveService: _Drive(rawPayload: payload),
        deckRepository: decks,
        studyAnalyticsDao: analytics,
      );
      await expectLater(
        backup.restoreBackup('bad', onConflict: () async => RestoreMode.replace),
        throwsA(isA<FormatException>()),
      );
      expect(decks.mutations, isEmpty);
      expect(analytics.insertedSessions, isEmpty);
      expect(analytics.insertedLogs, isEmpty);
    }
  });

  test('RestoreMode.rename remaps session & review log IDs and preserves originals',
      () async {
    SharedPreferences.setMockInitialValues({'streak': 10, 'total_study_time': 6000});
    final prefs = AppPreferences();
    await prefs.init();

    final existingDeck = Deck(id: 'deck-orig', name: 'Core', sourceLanguage: 'en');
    final existingCard = Flashcard(
      id: 'card-orig',
      deckId: 'deck-orig',
      front: 'hello',
      back: 'xin chao',
    );
    final decks = _InMemoryDeckRepository(
      decks: {'deck-orig': existingDeck},
      cardsByDeck: {'deck-orig': [existingCard]},
    );
    final analytics = _FakeStudyAnalyticsDao();

    final payload = {
      'version': '1.1',
      'data': {
        'decks': [
          {
            'id': 'deck-orig',
            'name': 'Core',
            'source_language': 'en',
            'cards': [
              {'id': 'card-orig', 'front': 'hello', 'back': 'xin chao'}
            ],
          }
        ],
      },
      'study_sessions': [
        StudySession(
          id: 'sess-orig',
          deckId: 'deck-orig',
          startedAt: DateTime(2026, 12, 18),
          cardsStudied: 1,
          cardsCorrect: 1,
        ).toMap(),
      ],
      'review_logs': [
        ReviewLog(
          id: 'log-orig',
          flashcardId: 'card-orig',
          sessionId: 'sess-orig',
          reviewedAt: DateTime(2026, 12, 18),
          quality: 4,
          easinessFactorBefore: 2.5,
          easinessFactorAfter: 2.6,
          intervalBefore: 1,
          intervalAfter: 6,
        ).toMap(),
      ],
      'study_stats': {
        'streak': 3,
        'totalStudyMinutes': 10,
        'lastStudyDate': '2026-12-01',
      },
    };

    final backup = BackupRepository(
      driveService: _Drive(rawPayload: payload),
      deckRepository: decks,
      studyAnalyticsDao: analytics,
      appPreferences: prefs,
    );

    final result = await backup.restoreBackup(
      'rename-fixture',
      onConflict: () async => RestoreMode.rename,
    );
    expect(result.success, isTrue);
    expect(result.decksRestored, 1);
    expect(decks.decks.length, 2);

    final newDeckId = decks.decks.keys.singleWhere((id) => id != 'deck-orig');
    final newCardId = decks.cardsByDeck[newDeckId]!.single.id;
    expect(newCardId, isNot('card-orig'));

    final restoredSession = analytics.insertedSessions.single;
    expect(restoredSession.id, isNot('sess-orig'));
    expect(restoredSession.deckId, newDeckId);

    final restoredLog = analytics.insertedLogs.single;
    expect(restoredLog.id, isNot('log-orig'));
    expect(restoredLog.flashcardId, newCardId);
    expect(restoredLog.sessionId, restoredSession.id);

    // Rename must not lower higher existing streak/study time.
    expect(prefs.streak, 10);
    expect(prefs.totalStudyTime, 6000);
  });

  test('Merge does not overwrite higher existing streak, while Replace does',
      () async {
    SharedPreferences.setMockInitialValues({'streak': 12, 'total_study_time': 7200});
    final prefs = AppPreferences();
    await prefs.init();

    final payload = {
      'version': '1.1',
      'data': {
        'decks': [
          {
            'id': 'deck-s',
            'name': 'Streak Deck',
            'source_language': 'en',
            'cards': [],
          }
        ],
      },
      'study_stats': {
        'streak': 4,
        'totalStudyMinutes': 20,
        'lastStudyDate': '2026-12-10',
      },
    };

    final mergeDecks = _InMemoryDeckRepository(
      decks: {'deck-s': Deck(id: 'deck-s', name: 'Streak Deck', sourceLanguage: 'en')},
    );
    final backup = BackupRepository(
      driveService: _Drive(rawPayload: payload),
      deckRepository: mergeDecks,
      studyAnalyticsDao: _FakeStudyAnalyticsDao(),
      appPreferences: prefs,
    );
    await backup.restoreBackup('s', onConflict: () async => RestoreMode.merge);
    expect(prefs.streak, 12);
    expect(prefs.totalStudyTime, 7200);

    await backup.restoreBackup('s', onConflict: () async => RestoreMode.replace);
    expect(prefs.streak, 4);
    expect(prefs.totalStudyTime, 1200);
  });

  test('Merge retry recovers missing cards from partially restored deck without touching existing cards',
      () async {
    final existingDeck = Deck(id: 'partial-deck', name: 'Web Deck', sourceLanguage: 'en');
    final alreadyPresentById = Flashcard(
      id: 'c1',
      deckId: 'partial-deck',
      front: 'one',
      back: 'mot',
    );
    final alreadyPresentByContent = Flashcard(
      id: 'remote-server-id-2',
      deckId: 'partial-deck',
      front: 'two',
      back: 'hai',
    );
    final unrelatedLocalCard = Flashcard(
      id: 'local-extra',
      deckId: 'partial-deck',
      front: 'custom',
      back: 'rieng',
    );

    final decks = _InMemoryDeckRepository(
      decks: {'partial-deck': existingDeck},
      cardsByDeck: {
        'partial-deck': [
          alreadyPresentById,
          alreadyPresentByContent,
          unrelatedLocalCard,
        ],
      },
    );

    final drive = _Drive(
      decks: [
        {
          'id': 'partial-deck',
          'name': 'Web Deck',
          'source_language': 'en',
          'cards': [
            {'id': 'c1', 'front': 'one', 'back': 'mot'},
            {'id': 'c2', 'front': 'two', 'back': 'hai'},
            {'id': 'c3', 'front': 'three', 'back': 'ba'},
            {'id': 'c4', 'front': 'four', 'back': 'bon'},
          ],
        }
      ],
    );

    final backup = BackupRepository(
      driveService: drive,
      deckRepository: decks,
      studyAnalyticsDao: _FakeStudyAnalyticsDao(),
    );

    // First Merge retry: recovers ONLY c3 & c4, leaves existing 3 cards intact.
    final first = await backup.restoreBackup(
      'partial-fixture',
      onConflict: () async => RestoreMode.merge,
    );
    expect(first.success, isTrue);
    expect(first.decksSkipped, 0);
    expect(first.cardsRestored, 2);
    expect(decks.insertedMissingCalls, 1);
    expect(
      decks.cardsByDeck['partial-deck']!.map((c) => c.front).toList(),
      ['one', 'two', 'custom', 'three', 'four'],
    );
    expect(
      decks.cardsByDeck['partial-deck']!.any((c) => c.id == 'local-extra'),
      isTrue,
    );

    // Second Merge retry: all backup cards are now present -> skips cleanly.
    final second = await backup.restoreBackup(
      'partial-fixture',
      onConflict: () async => RestoreMode.merge,
    );
    expect(second.success, isTrue);
    expect(second.decksSkipped, 1);
    expect(second.cardsRestored, 0);
    expect(decks.insertedMissingCalls, 1);
  });
}

class _DeckDao extends DeckDao {
  int writes = 0;
  @override
  Future<bool> exists(String id) async => true;
  @override
  Future<int> insert(Deck deck) async {
    writes++;
    return 1;
  }
}

class _DeckRepository extends DeckRepository {
  final mutations = <String>[];
  @override
  Future<bool> deckExists(String id) async => true;
  @override
  Future<void> deleteDeck(String id) async {
    mutations.add('delete');
  }

  @override
  Future<Deck> importDeck(Map<String, dynamic> json,
      {bool overwrite = false}) async {
    mutations.add('import');
    return Deck.fromJson((json['decks'] as List).first as Map<String, dynamic>);
  }
}

class _Drive implements GoogleDriveService {
  final bool duplicateCards;
  final void Function()? onDownload;
  final List<Map<String, dynamic>>? decks;
  final Map<String, dynamic>? rawPayload;
  _Drive({
    this.duplicateCards = false,
    this.onDownload,
    this.decks,
    this.rawPayload,
  });
  @override
  bool get isConnected => true;
  @override
  Future<Map<String, dynamic>?> downloadBackup(String id) async {
    onDownload?.call();
    if (rawPayload != null) return rawPayload;
    return {
      'data': {
        'decks': decks ??
            [
              {
                'id': 'first',
                'name': 'Valid',
                'source_language': 'en',
                'cards': duplicateCards
                    ? [
                        {'id': 'same', 'front': 'one', 'back': 'mot'}
                      ]
                    : []
              },
              {
                'id': 'second',
                'name': duplicateCards ? 'Valid too' : 123,
                'source_language': 'en',
                'cards': duplicateCards
                    ? [
                        {'id': 'same', 'front': 'two', 'back': 'hai'}
                      ]
                    : []
              },
            ]
      }
    };
  }

  @override
  dynamic noSuchMethod(Invocation invocation) => super.noSuchMethod(invocation);
}

class _RecordingDrive implements GoogleDriveService {
  Map<String, dynamic>? lastUploaded;

  @override
  bool get isConnected => true;

  @override
  Future<String?> uploadBackup(
    Map<String, dynamic> backupData, {
    void Function(int sent, int total)? onProgress,
  }) async {
    lastUploaded = backupData;
    return 'recorded-backup-id';
  }

  @override
  Future<Map<String, dynamic>?> downloadBackup(String id) async => lastUploaded;

  @override
  dynamic noSuchMethod(Invocation invocation) => super.noSuchMethod(invocation);
}

class _FakeFlashcardDao extends FlashcardDao {
  final Map<String, List<Flashcard>> cardsByDeck;
  _FakeFlashcardDao(this.cardsByDeck);

  @override
  Future<List<Flashcard>> getByDeckId(String deckId) async =>
      List<Flashcard>.from(cardsByDeck[deckId] ?? const []);
}

class _FakeStudyAnalyticsDao extends StudyAnalyticsDao {
  final List<StudySession> sessions;
  final List<ReviewLog> reviewLogs;
  final List<StudySession> insertedSessions = [];
  final List<ReviewLog> insertedLogs = [];

  _FakeStudyAnalyticsDao({
    this.sessions = const [],
    this.reviewLogs = const [],
  });

  @override
  Future<List<StudySession>> getSessionsSince(DateTime start) async => sessions;

  @override
  Future<List<ReviewLog>> getReviewLogsSince(DateTime start) async => reviewLogs;

  @override
  Future<void> insertSession(StudySession session) async {
    insertedSessions.add(session);
  }

  @override
  Future<void> insertReviewLog(
    ReviewLog log, {
    DatabaseExecutor? executor,
  }) async {
    insertedLogs.add(log);
  }
}

class _InMemoryDeckRepository extends DeckRepository {
  final Map<String, Deck> decks;
  final Map<String, List<Flashcard>> cardsByDeck;
  int insertedMissingCalls = 0;

  _InMemoryDeckRepository({
    Map<String, Deck>? decks,
    Map<String, List<Flashcard>>? cardsByDeck,
  })  : decks = decks ?? <String, Deck>{},
        cardsByDeck = cardsByDeck ?? <String, List<Flashcard>>{};

  @override
  Future<List<Deck>> getAllDecks() async => decks.values.toList();

  @override
  Future<bool> deckExists(String id) async => decks.containsKey(id);

  @override
  Future<List<Flashcard>> getDeckCards(String deckId) async =>
      List<Flashcard>.from(cardsByDeck[deckId] ?? const []);

  @override
  Future<void> insertMissingCards(
    String deckId,
    List<Flashcard> cards, {
    required String? ownerUserId,
  }) async {
    insertedMissingCalls++;
    cardsByDeck.putIfAbsent(deckId, () => <Flashcard>[]).addAll(cards);
  }

  @override
  Future<Deck> importDeck(Map<String, dynamic> json,
      {bool overwrite = false}) async {
    final deckData =
        (json['decks'] as List).first as Map<String, dynamic>;
    final deck = Deck.fromJson(deckData);
    final cards = DeckRepository.parseImportCards(deckData, deck.id);
    decks[deck.id] = deck;
    cardsByDeck[deck.id] = cards;
    return deck;
  }
}
