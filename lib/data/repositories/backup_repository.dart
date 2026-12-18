import 'dart:convert';
import 'package:flutter/foundation.dart';
import 'package:package_info_plus/package_info_plus.dart';
import 'package:uuid/uuid.dart';
import '../models/backup_metadata.dart';
import '../models/deck.dart';
import '../models/review_log.dart';
import '../models/study_session.dart';
import '../api/api_client.dart';
import '../auth/alpha_auth_session.dart';
import '../services/google_drive_service.dart';
import 'deck_repository.dart';
import '../local/database/flashcard_dao.dart';
import '../local/database/study_analytics_dao.dart';
import '../local/preferences/app_preferences.dart';

/// Repository for backup/restore operations using Google Drive
class BackupRepository {
  static const String backupFormatVersion = '1.1';

  final GoogleDriveService _driveService;
  final DeckRepository _deckRepository;
  final FlashcardDao _flashcardDao;
  final StudyAnalyticsDao _studyAnalyticsDao;
  final AppPreferences _appPreferences;

  BackupRepository({
    GoogleDriveService? driveService,
    DeckRepository? deckRepository,
    FlashcardDao? flashcardDao,
    StudyAnalyticsDao? studyAnalyticsDao,
    AppPreferences? appPreferences,
  })  : _driveService = driveService ?? GoogleDriveService(),
        _deckRepository = deckRepository ?? DeckRepository(),
        _flashcardDao = flashcardDao ?? FlashcardDao(),
        _studyAnalyticsDao = studyAnalyticsDao ?? StudyAnalyticsDao(),
        _appPreferences = appPreferences ?? AppPreferences();

  bool get isConnected => _driveService.isConnected;
  String? get userEmail => _driveService.userEmail;

  /// Connect to Google Drive
  Future<bool> connect({bool silentOnly = false}) async {
    return await _driveService.connect(silentOnly: silentOnly);
  }

  /// Disconnect from Google Drive
  Future<void> disconnect() async {
    await _driveService.disconnect();
  }

  /// Check current connection status
  Future<bool> checkConnection() async {
    return await _driveService.checkConnection();
  }

  /// Create a full backup of all decks and cards
  Future<BackupMetadata> createBackup({
    void Function(String status, double progress)? onProgress,
  }) async {
    if (!_driveService.isConnected) {
      throw Exception('Not connected to Google Drive');
    }

    onProgress?.call('Preparing data...', 0.1);

    // Get all decks
    final decks = await _deckRepository.getAllDecks();

    // Build export data for all decks
    final deckDataList = <Map<String, dynamic>>[];
    int totalCards = 0;

    for (int i = 0; i < decks.length; i++) {
      final deck = decks[i];
      final cards = await _flashcardDao.getByDeckId(deck.id);
      totalCards += cards.length;
      deckDataList.add(deck.toJson(cards));

      final progress = 0.1 + (0.4 * (i + 1) / decks.length);
      onProgress?.call('Exporting deck ${i + 1}/${decks.length}...', progress);
    }

    onProgress?.call('Building backup...', 0.5);

    // Get app version
    final packageInfo = await PackageInfo.fromPlatform();
    final createdAt = DateTime.now();

    // Create backup data (v1.1)
    final backupData = <String, dynamic>{
      'backup_version': backupFormatVersion,
      'version': backupFormatVersion,
      'app_version': packageInfo.version,
      'created_at': createdAt.toIso8601String(),
      'summary': {
        'deck_count': decks.length,
        'card_count': totalCards,
      },
      'data': {
        'version': backupFormatVersion,
        'exported_at': createdAt.toIso8601String(),
        'decks': deckDataList,
      },
    };

    if (!kIsWeb) {
      final epoch = DateTime.fromMillisecondsSinceEpoch(0);
      final sessions = await _studyAnalyticsDao.getSessionsSince(epoch);
      final reviewLogs = await _studyAnalyticsDao.getReviewLogsSince(epoch);
      backupData['study_sessions'] = sessions.map((s) => s.toMap()).toList();
      backupData['review_logs'] = reviewLogs.map((l) => l.toMap()).toList();
      final studyStats = _readStudyStats();
      if (studyStats != null) {
        backupData['study_stats'] = studyStats;
      }
    }

    onProgress?.call('Uploading to Google Drive...', 0.6);

    // Upload to Google Drive
    final fileId = await _driveService.uploadBackup(backupData);

    if (fileId == null) {
      throw Exception('Failed to upload backup');
    }

    onProgress?.call('Complete!', 1.0);

    return BackupMetadata(
      id: fileId,
      name: 'vocabflip_backup',
      backupVersion: backupFormatVersion,
      appVersion: packageInfo.version,
      createdAt: createdAt,
      deckCount: decks.length,
      cardCount: totalCards,
    );
  }

  /// List all available backups
  Future<List<BackupMetadata>> listBackups() async {
    if (!_driveService.isConnected) {
      throw Exception('Not connected to Google Drive');
    }

    final files = await _driveService.listBackups();
    final backups = <BackupMetadata>[];

    for (final file in files) {
      try {
        // Get metadata from file
        final metadata = await _driveService.getBackupMetadata(file.id);
        if (metadata != null) {
          backups.add(BackupMetadata.fromJson(metadata,
              fileId: file.id, size: file.size));
        } else {
          // Fallback to basic info from file
          backups.add(BackupMetadata(
            id: file.id,
            name: file.name,
            backupVersion: 'Unknown',
            appVersion: 'Unknown',
            createdAt: file.createdAt,
            deckCount: 0,
            cardCount: 0,
            fileSize: file.size,
          ));
        }
      } catch (e) {
        debugPrint('Error getting metadata for ${file.id}: $e');
        // Add with basic info on error
        backups.add(BackupMetadata(
          id: file.id,
          name: file.name,
          backupVersion: 'Unknown',
          appVersion: 'Unknown',
          createdAt: file.createdAt,
          deckCount: 0,
          cardCount: 0,
          fileSize: file.size,
        ));
      }
    }

    return backups;
  }

  /// Restore from a backup
  Future<RestoreResult> restoreBackup(
    String backupId, {
    Future<RestoreMode?> Function()? onConflict,
    void Function(String status, double progress)? onProgress,
  }) async {
    final owner = AlphaAuthSession().userId;
    final version = ApiClient().sessionVersion;
    void checkSession() {
      if (owner != AlphaAuthSession().userId ||
          version != ApiClient().sessionVersion) {
        throw StateError('Account changed during restore');
      }
    }

    if (!_driveService.isConnected) {
      throw Exception('Not connected to Google Drive');
    }

    onProgress?.call('Downloading backup...', 0.1);

    // Download backup data
    final backupData = await _driveService.downloadBackup(backupId);
    checkSession();
    if (backupData == null) {
      throw Exception('Failed to download backup');
    }

    onProgress?.call('Validating backup...', 0.2);

    // Validate backup format
    final data = backupData['data'] as Map<String, dynamic>?;
    if (data == null || !data.containsKey('decks')) {
      throw Exception('Invalid backup format');
    }

    final decksList = jsonDecode(jsonEncode(data['decks'])) as List<dynamic>;
    final ids = <String>{};
    final cardIds = <String>{};
    for (final value in decksList) {
      final deckData = value as Map<String, dynamic>;
      final deck = Deck.fromJson(deckData);
      deck.toMap();
      for (final card in DeckRepository.parseImportCards(deckData, deck.id)) {
        if (!cardIds.add(card.id)) {
          throw const FormatException('Duplicate card IDs across decks');
        }
      }
      if (!ids.add(deck.id)) throw const FormatException('Duplicate deck IDs');
    }

    // Validate optional v1.1 analytics & stats upfront BEFORE any mutation.
    final parsedSessions = _parseStudySessions(backupData['study_sessions']);
    final parsedReviewLogs = _parseReviewLogs(backupData['review_logs']);
    final parsedStudyStats = _parseStudyStats(backupData['study_stats']);

    if (decksList.isEmpty) {
      if (!kIsWeb) {
        checkSession();
        await _restoreAnalyticsAndStats(
          sessions: parsedSessions,
          reviewLogs: parsedReviewLogs,
          studyStats: parsedStudyStats,
          mode: RestoreMode.merge,
          deckIdMap: const {},
          cardIdMap: const {},
          checkSession: checkSession,
        );
      }
      return const RestoreResult(
        success: true,
        decksRestored: 0,
        cardsRestored: 0,
        decksSkipped: 0,
      );
    }

    onProgress?.call('Checking for conflicts...', 0.25);
    bool hasConflicts = false;
    for (int i = 0; i < decksList.length; i++) {
      final deckData = decksList[i] as Map<String, dynamic>;
      final deckId = deckData['id'] as String?;
      if (deckId != null && await _deckRepository.deckExists(deckId)) {
        hasConflicts = true;
        break;
      }
    }

    checkSession();
    RestoreMode mode = RestoreMode.merge;
    if (hasConflicts && onConflict != null) {
      final selectedMode = await onConflict();
      checkSession();
      if (selectedMode == null) {
        // User cancelled the restore
        return const RestoreResult(
          success: false,
          decksRestored: 0,
          cardsRestored: 0,
          decksSkipped: 0,
          error: 'Restore cancelled by user',
        );
      }
      mode = selectedMode;
    }

    if (kIsWeb && hasConflicts && mode == RestoreMode.replace) {
      return const RestoreResult(
          success: false,
          decksRestored: 0,
          cardsRestored: 0,
          decksSkipped: 0,
          error: 'Atomic replacement is unavailable on web');
    }

    onProgress?.call('Restoring decks...', 0.3);

    int decksRestored = 0;
    int cardsRestored = 0;
    int decksSkipped = 0;
    String? restoreError;
    final deckIdMap = <String, String>{};
    final cardIdMap = <String, String>{};
    const uuid = Uuid();

    for (int i = 0; i < decksList.length; i++) {
      checkSession();
      try {
        final deckData = decksList[i] as Map<String, dynamic>;
        final importData = {
          'version': data['version'] ?? '1.0',
          'decks': [deckData],
        };

        // Check if deck exists
        final deckId = deckData['id'] as String?;
        bool exists = false;
        if (deckId != null) {
          exists = await _deckRepository.deckExists(deckId);
          checkSession();
        }

        if (exists && mode == RestoreMode.merge) {
          final backupCards =
              DeckRepository.parseImportCards(deckData, deckId!);
          if (backupCards.isEmpty) {
            decksSkipped++;
            debugPrint('Skipping existing deck: $deckId');
          } else {
            final existingCards = await _deckRepository.getDeckCards(deckId);
            checkSession();
            final existingIds = existingCards.map((c) => c.id).toSet();
            final existingContentKeys = existingCards
                .map((c) => _cardContentKey(c.front, c.back))
                .toSet();
            final missingCards = backupCards.where((card) {
              if (existingIds.contains(card.id)) return false;
              if (existingContentKeys
                  .contains(_cardContentKey(card.front, card.back))) {
                return false;
              }
              return true;
            }).toList();

            if (missingCards.isEmpty) {
              decksSkipped++;
              debugPrint(
                  'Skipping existing deck (all cards present): $deckId');
            } else {
              await _deckRepository.insertMissingCards(
                deckId,
                missingCards,
                ownerUserId: owner,
              );
              checkSession();
              cardsRestored += missingCards.length;
              debugPrint(
                  'Recovered ${missingCards.length} missing cards in deck: $deckId');
            }
          }
        } else {
          // Rename if mode is rename
          if (exists && mode == RestoreMode.rename) {
            final baseName = deckData['name'] as String? ?? 'Restored Deck';
            deckData['name'] =
                '$baseName (${DateTime.now().millisecondsSinceEpoch.toString().substring(8)})';
            final newDeckId = uuid.v4();
            if (deckId != null) {
              deckIdMap[deckId] = newDeckId;
            }
            deckData['id'] = newDeckId;

            final cards = deckData['cards'] as List<dynamic>?;
            if (cards != null) {
              for (var card in cards) {
                if (card is Map<String, dynamic>) {
                  final oldCardId = card['id'] as String?;
                  final newCardId = uuid.v4();
                  if (oldCardId != null) {
                    cardIdMap[oldCardId] = newCardId;
                  }
                  card['id'] = newCardId;
                  card.remove('deckId');
                }
              }
            }
          }

          final deck = await _deckRepository.importDeck(importData,
              overwrite: exists && mode == RestoreMode.replace);
          checkSession();
          decksRestored++;

          final cardCount = (deckData['cards'] as List?)?.length ?? 0;
          cardsRestored += cardCount;

          debugPrint('Restored deck: ${deck.name} with $cardCount cards');
        }
      } catch (e) {
        checkSession();
        restoreError = 'Failed to restore deck ${i + 1}';
        break;
      }

      final progress = 0.3 + (0.6 * (i + 1) / decksList.length);
      onProgress?.call(
          'Restoring deck ${i + 1}/${decksList.length}...', progress);
    }

    if (restoreError == null && !kIsWeb) {
      checkSession();
      await _restoreAnalyticsAndStats(
        sessions: parsedSessions,
        reviewLogs: parsedReviewLogs,
        studyStats: parsedStudyStats,
        mode: mode,
        deckIdMap: deckIdMap,
        cardIdMap: cardIdMap,
        checkSession: checkSession,
      );
    }

    onProgress?.call('Complete!', 1.0);

    return RestoreResult(
      success: restoreError == null,
      decksRestored: decksRestored,
      cardsRestored: cardsRestored,
      decksSkipped: decksSkipped,
      error: restoreError,
    );
  }

  Map<String, dynamic>? _readStudyStats() {
    try {
      final totalSeconds = _appPreferences.totalStudyTime;
      return {
        'streak': _appPreferences.streak,
        'totalStudySeconds': totalSeconds,
        'totalStudyMinutes': totalSeconds ~/ 60,
        'lastStudyDate': _appPreferences.lastStudyDate,
      };
    } catch (_) {
      return null;
    }
  }

  static String _cardContentKey(String front, String back) =>
      '${front.trim().toLowerCase()}\u0000${back.trim().toLowerCase()}';

  static List<StudySession> _parseStudySessions(Object? raw) {
    if (raw == null) return const [];
    if (raw is! List) {
      throw const FormatException('Invalid study_sessions format');
    }
    final sessions = <StudySession>[];
    final ids = <String>{};
    for (final item in raw) {
      if (item is! Map) {
        throw const FormatException('Invalid study_session entry');
      }
      try {
        final session = StudySession.fromMap(Map<String, dynamic>.from(item));
        if (session.id.trim().isEmpty ||
            session.deckId.trim().isEmpty ||
            session.cardsStudied < 0 ||
            session.cardsCorrect < 0 ||
            session.cardsIncorrect < 0 ||
            session.totalTimeSeconds < 0) {
          throw const FormatException('Invalid study_session values');
        }
        if (!ids.add(session.id)) {
          throw const FormatException('Duplicate study_session IDs');
        }
        session.toMap();
        sessions.add(session);
      } on FormatException {
        rethrow;
      } catch (e) {
        throw FormatException('Invalid study_session entry: $e');
      }
    }
    return sessions;
  }

  static List<ReviewLog> _parseReviewLogs(Object? raw) {
    if (raw == null) return const [];
    if (raw is! List) {
      throw const FormatException('Invalid review_logs format');
    }
    final logs = <ReviewLog>[];
    final ids = <String>{};
    for (final item in raw) {
      if (item is! Map) {
        throw const FormatException('Invalid review_log entry');
      }
      try {
        final log = ReviewLog.fromMap(Map<String, dynamic>.from(item));
        if (log.id.trim().isEmpty ||
            log.flashcardId.trim().isEmpty ||
            log.sessionId.trim().isEmpty ||
            log.quality < 0 ||
            log.responseTimeMs < 0) {
          throw const FormatException('Invalid review_log values');
        }
        if (!ids.add(log.id)) {
          throw const FormatException('Duplicate review_log IDs');
        }
        log.toMap();
        logs.add(log);
      } on FormatException {
        rethrow;
      } catch (e) {
        throw FormatException('Invalid review_log entry: $e');
      }
    }
    return logs;
  }

  static _ParsedStudyStats? _parseStudyStats(Object? raw) {
    if (raw == null) return null;
    if (raw is! Map) {
      throw const FormatException('Invalid study_stats format');
    }
    final map = Map<String, dynamic>.from(raw);
    int? parseNonNegInt(String key) {
      final value = map[key];
      if (value == null) return null;
      if (value is! int || value < 0) {
        throw FormatException('Invalid study_stats.$key');
      }
      return value;
    }

    final streak = parseNonNegInt('streak');
    final totalSeconds = parseNonNegInt('totalStudySeconds');
    final totalMinutes = parseNonNegInt('totalStudyMinutes');
    final rawDate = map['lastStudyDate'];
    String? lastStudyDate;
    if (rawDate != null) {
      if (rawDate is! String) {
        throw const FormatException('Invalid study_stats.lastStudyDate');
      }
      if (rawDate.isNotEmpty && DateTime.tryParse(rawDate) == null) {
        throw const FormatException('Invalid study_stats.lastStudyDate format');
      }
      lastStudyDate = rawDate;
    }

    return _ParsedStudyStats(
      streak: streak,
      totalStudySeconds:
          totalSeconds ?? (totalMinutes != null ? totalMinutes * 60 : null),
      lastStudyDate: lastStudyDate,
    );
  }

  Future<void> _restoreAnalyticsAndStats({
    required List<StudySession> sessions,
    required List<ReviewLog> reviewLogs,
    required _ParsedStudyStats? studyStats,
    required RestoreMode mode,
    required Map<String, String> deckIdMap,
    required Map<String, String> cardIdMap,
    required void Function() checkSession,
  }) async {
    const uuid = Uuid();
    final sessionIdMap = <String, String>{};

    for (final session in sessions) {
      checkSession();
      final remappedDeckId =
          mode == RestoreMode.rename ? deckIdMap[session.deckId] : null;
      if (remappedDeckId != null) {
        final newSessionId = uuid.v4();
        sessionIdMap[session.id] = newSessionId;
        await _studyAnalyticsDao.insertSession(
          session.copyWith(id: newSessionId, deckId: remappedDeckId),
        );
      } else {
        await _studyAnalyticsDao.insertSession(session);
      }
    }

    for (final log in reviewLogs) {
      checkSession();
      final remappedCardId =
          mode == RestoreMode.rename ? cardIdMap[log.flashcardId] : null;
      final remappedSessionId =
          mode == RestoreMode.rename ? sessionIdMap[log.sessionId] : null;
      if (remappedCardId != null || remappedSessionId != null) {
        await _studyAnalyticsDao.insertReviewLog(
          log.copyWith(
            id: uuid.v4(),
            flashcardId: remappedCardId ?? log.flashcardId,
            sessionId: remappedSessionId ?? log.sessionId,
          ),
        );
      } else {
        await _studyAnalyticsDao.insertReviewLog(log);
      }
    }

    if (studyStats != null) {
      checkSession();
      await _restoreStudyStats(studyStats, mode);
    }
  }

  Future<void> _restoreStudyStats(
    _ParsedStudyStats stats,
    RestoreMode mode,
  ) async {
    try {
      if (stats.streak != null) {
        if (mode == RestoreMode.replace ||
            stats.streak! > _appPreferences.streak) {
          await _appPreferences.setStreak(stats.streak!);
        }
      }
      if (stats.totalStudySeconds != null) {
        if (mode == RestoreMode.replace ||
            stats.totalStudySeconds! > _appPreferences.totalStudyTime) {
          await _appPreferences.setTotalStudyTime(stats.totalStudySeconds!);
        }
      }
      if (stats.lastStudyDate != null && stats.lastStudyDate!.isNotEmpty) {
        final existingDate = _appPreferences.lastStudyDate;
        if (mode == RestoreMode.replace ||
            existingDate == null ||
            existingDate.isEmpty ||
            stats.lastStudyDate!.compareTo(existingDate) > 0) {
          await _appPreferences.setLastStudyDate(stats.lastStudyDate!);
        }
      }
    } catch (e) {
      debugPrint('BackupRepository: Skipping study_stats restore: $e');
    }
  }

  /// Delete a backup from Google Drive
  Future<void> deleteBackup(String backupId) async {
    if (!_driveService.isConnected) {
      throw Exception('Not connected to Google Drive');
    }

    await _driveService.deleteBackup(backupId);
  }

  /// Get backup details without full download
  Future<BackupMetadata?> getBackupDetails(String backupId) async {
    if (!_driveService.isConnected) {
      throw Exception('Not connected to Google Drive');
    }

    final metadata = await _driveService.getBackupMetadata(backupId);
    if (metadata == null) return null;

    return BackupMetadata.fromJson(metadata, fileId: backupId);
  }
}

enum RestoreMode {
  merge,
  replace,
  rename,
}

/// Result of a restore operation
class RestoreResult {
  final bool success;
  final int decksRestored;
  final int cardsRestored;
  final int decksSkipped;
  final String? error;

  const RestoreResult({
    required this.success,
    required this.decksRestored,
    required this.cardsRestored,
    required this.decksSkipped,
    this.error,
  });

  @override
  String toString() =>
      'RestoreResult(decks: $decksRestored, cards: $cardsRestored, skipped: $decksSkipped)';
}

class _ParsedStudyStats {
  final int? streak;
  final int? totalStudySeconds;
  final String? lastStudyDate;

  const _ParsedStudyStats({
    this.streak,
    this.totalStudySeconds,
    this.lastStudyDate,
  });
}
