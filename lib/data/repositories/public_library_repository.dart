import 'dart:io';
import 'package:flutter/foundation.dart' as flutter;
import 'package:uuid/uuid.dart';
import '../models/deck.dart';
import '../models/flashcard.dart';
import '../models/public_deck.dart';
import '../models/public_flashcard.dart';
import '../models/public_profile.dart';
import '../models/deck_rating.dart';
import '../models/category.dart';
import '../models/imported_deck_link.dart';
import '../models/sync_notification.dart';
import '../remote/mongo/mongo_public_library_service.dart';
import '../remote/mongo/mongo_rating_service.dart';
import '../remote/mongo/mongo_sync_service.dart';
import '../local/database/deck_dao.dart';
import '../local/database/flashcard_dao.dart';
import '../services/cloudinary_service.dart';
import '../services/image_service.dart';
import '../auth/alpha_auth_session.dart';
import '../api/api_client.dart';
import 'deck_repository.dart';
import 'flashcard_repository.dart';

/// Repository for public library operations
/// Coordinates between remote MongoDB/B2 services and local database.
class PublicLibraryRepository {
  final MongoPublicLibraryService _libraryService;
  final MongoRatingService _ratingService = MongoRatingService();
  final MongoSyncService _syncService;
  final DeckDao _deckDao;
  final FlashcardDao _flashcardDao;
  final FlashcardRepository _flashcardRepository;
  final DeckRepository _deckRepository;
  final CloudinaryService _cloudinaryService = CloudinaryService();
  final ImageService _imageService = ImageService();

  PublicLibraryRepository(
      {MongoPublicLibraryService? libraryService,
      MongoSyncService? syncService,
      DeckDao? deckDao,
      FlashcardDao? flashcardDao,
      DeckRepository? deckRepository,
      FlashcardRepository? flashcardRepository})
      : _libraryService = libraryService ?? MongoPublicLibraryService(),
        _syncService = syncService ?? MongoSyncService(),
        _deckDao = deckDao ?? DeckDao(),
        _flashcardDao = flashcardDao ?? FlashcardDao(),
        _deckRepository = deckRepository ?? DeckRepository(),
        _flashcardRepository = flashcardRepository ?? FlashcardRepository();

  /// Parse comma-separated field types string to List<CardFieldType>
  static List<CardFieldType>? _parseFieldTypes(String? str) {
    if (str == null || str.isEmpty) return null;
    try {
      return str
          .split(',')
          .map((s) => CardFieldType.values.firstWhere((f) => f.name == s))
          .toList();
    } catch (_) {
      return null;
    }
  }

  // ===== Browse & Search =====

  /// Get all available categories
  Future<List<Category>> getCategories() => _libraryService.getCategories();

  /// Browse public decks with filters
  Future<List<PublicDeck>> browse({
    LibraryFilter? filter,
    int limit = 10,
    int offset = 0,
  }) =>
      _libraryService.browse(filter: filter, limit: limit, offset: offset);

  /// Search public decks
  Future<List<PublicDeck>> search(String query,
          {int limit = 10, int offset = 0}) =>
      _libraryService.search(query, limit: limit, offset: offset);

  /// Get a single public deck
  Future<PublicDeck?> getPublicDeck(String deckId) =>
      _libraryService.getDeck(deckId);

  /// Get flashcards for a public deck (preview)
  Future<List<PublicFlashcard>> getPublicFlashcards(String publicDeckId,
          {int? limit}) =>
      _libraryService.getFlashcards(publicDeckId, limit: limit);

  /// Get featured decks for homepage
  Future<List<PublicDeck>> getFeaturedDecks({int limit = 10}) =>
      _libraryService.getFeaturedDecks(limit: limit);

  /// Get top rated decks
  Future<List<PublicDeck>> getTopRatedDecks({int limit = 10}) =>
      _libraryService.getTopRatedDecks(limit: limit);

  /// Get newest decks
  Future<List<PublicDeck>> getNewestDecks({int limit = 10, int offset = 0}) =>
      _libraryService.getNewestDecks(limit: limit, offset: offset);

  // ===== Author Profiles =====

  /// Get a public profile for an author
  Future<PublicProfile?> getAuthorProfile(String authorId) =>
      _libraryService.getAuthorProfile(authorId);

  // ===== Import =====

  /// Import a public deck to local storage
  /// Creates a local copy and establishes a link for sync
  /// [onImageProgress] callback for image download progress
  Future<Deck> importDeck(
    String publicDeckId, {
    ImageProgressCallback? onImageProgress,
  }) async {
    // Get the public deck and its flashcards
    final owner = AlphaAuthSession().userId;
    final version = ApiClient().sessionVersion;
    void checkSession() {
      if (owner != AlphaAuthSession().userId ||
          version != ApiClient().sessionVersion) {
        throw StateError('Account changed during import');
      }
    }

    final publicDeck = await _libraryService.getDeck(publicDeckId);
    if (publicDeck == null) {
      throw Exception('Public deck not found');
    }

    final publicFlashcards = await _libraryService.getFlashcards(publicDeckId);

    // Count total images to download
    final cardsWithImages = publicFlashcards
        .where((pf) =>
            (pf.frontImageUrl != null && pf.frontImageUrl!.isNotEmpty) ||
            (pf.backImageUrl != null && pf.backImageUrl!.isNotEmpty))
        .toList();

    int totalImages = 0;
    for (final pf in cardsWithImages) {
      if (pf.frontImageUrl != null && pf.frontImageUrl!.isNotEmpty) {
        totalImages++;
      }
      if (pf.backImageUrl != null && pf.backImageUrl!.isNotEmpty) {
        totalImages++;
      }
    }

    // Get local image directory
    String? localImageDir;
    if (!flutter.kIsWeb && totalImages > 0) {
      localImageDir = await _cloudinaryService.getImageDirectory();
    }

    // Create local deck
    final localDeck = Deck(
      id: const Uuid().v4().toUpperCase(),
      name: publicDeck.name,
      description: publicDeck.description,
      sourceLanguage: publicDeck.sourceLanguage,
      targetLanguage: publicDeck.targetLanguage,
      linkedPublicDeckId: publicDeckId,
      linkedVersion: publicDeck.version,
      wasImported: true,
      category: publicDeck.categoryId,
      tags: publicDeck.tags,
      imagePath: publicDeck.imageUrl,
      frontFields: _parseFieldTypes(publicDeck.frontFields),
      backFields: _parseFieldTypes(publicDeck.backFields),
    );

    // Download images and create flashcards
    int imageCompleted = 0;
    int imageFailed = 0;
    final localFlashcards = <Flashcard>[];

    for (final pf in publicFlashcards) {
      String? localFrontImage;
      String? localBackImage;

      // Download front image
      if (pf.frontImageUrl != null && pf.frontImageUrl!.isNotEmpty) {
        if (flutter.kIsWeb) {
          localFrontImage = pf.frontImageUrl;
        } else if (localImageDir != null) {
          localFrontImage = await _cloudinaryService.downloadImage(
              pf.frontImageUrl!, localImageDir);
        }
        imageCompleted++;
        if (!flutter.kIsWeb && localFrontImage == null) imageFailed++;
        onImageProgress?.call(imageCompleted, totalImages, imageFailed);
      }

      // Download back image
      if (pf.backImageUrl != null && pf.backImageUrl!.isNotEmpty) {
        if (flutter.kIsWeb) {
          localBackImage = pf.backImageUrl;
        } else if (localImageDir != null) {
          localBackImage = await _cloudinaryService.downloadImage(
              pf.backImageUrl!, localImageDir);
        }
        imageCompleted++;
        if (!flutter.kIsWeb && localBackImage == null) imageFailed++;
        onImageProgress?.call(imageCompleted, totalImages, imageFailed);
      }

      localFlashcards.add(Flashcard(
        id: const Uuid().v4(),
        deckId: localDeck.id,
        sourceCardId: pf.id,
        front: pf.front,
        frontPhonetic: pf.frontPhonetic,
        back: pf.back,
        example: pf.example,
        notes: pf.notes,
        tags: pf.tags,
        frontImageUrl: localFrontImage,
        backImageUrl: localBackImage,
        shareImage: pf.shareImage,
      ));
    }

    checkSession();
    await _deckRepository
        .saveImportedDeck(localDeck, localFlashcards, ownerUserId: owner);
    checkSession();

    // Record the import link
    await _syncService.recordImport(
      publicDeckId: publicDeckId,
      localDeckId: localDeck.id,
      importedVersion: publicDeck.version,
    );
    checkSession();

    // Increment download count
    await _libraryService.incrementDownloadCount(publicDeckId);

    return localDeck;
  }

  /// Check if a public deck is already imported
  Future<bool> isImported(String publicDeckId) async {
    final decks = await _deckDao.getAll();
    return decks.any((d) => d.linkedPublicDeckId == publicDeckId);
  }

  /// Get import link for a local deck
  Future<ImportedDeckLink?> getImportLink(String localDeckId) =>
      _syncService.getImportLink(localDeckId);

  // ===== Sync =====

  /// Check for updates on all imported decks
  Future<List<({ImportedDeckLink link, PublicDeck deck})>> checkForUpdates() =>
      _syncService.checkAllUpdates();

  /// Sync an imported deck with its source
  /// Keeps learning progress, updates content
  Future<void> syncDeck(String localDeckId) async {
    final owner = AlphaAuthSession().userId;
    final version = ApiClient().sessionVersion;
    void checkSession() {
      if (owner != AlphaAuthSession().userId ||
          version != ApiClient().sessionVersion) {
        throw StateError('Account changed during public deck update');
      }
    }

    final link = await _syncService.getImportLink(localDeckId);
    if (link == null) {
      throw Exception('Deck is not linked to a public deck');
    }

    // Get current public deck and flashcards
    final publicDeck = await _libraryService.getDeck(link.publicDeckId);
    if (publicDeck == null) {
      throw Exception('Source public deck not found');
    }

    if (publicDeck.version <= link.importedVersion) {
      return; // Already up to date
    }

    final publicFlashcards =
        await _libraryService.getFlashcards(link.publicDeckId);

    // Get existing local flashcards (to preserve learning progress)
    final localFlashcards = await _flashcardDao.getByDeckId(localDeckId);
    checkSession();

    String normalizeFront(String value) => value.trim().toLowerCase();

    // Pass 1: Match by exact sourceCardId == publicCard.id
    final localBySourceId = <String, Flashcard>{};
    for (final card in localFlashcards) {
      final sourceId = card.sourceCardId;
      if (sourceId != null && sourceId.isNotEmpty) {
        localBySourceId.putIfAbsent(sourceId, () => card);
      }
    }

    final matchedLocalIds = <String>{};
    final matchedLocalByPublicIndex = <int, Flashcard>{};
    final unmatchedPublicIndices = <int>[];

    for (var i = 0; i < publicFlashcards.length; i++) {
      final publicCard = publicFlashcards[i];
      final bySourceId =
          publicCard.id.isNotEmpty ? localBySourceId[publicCard.id] : null;
      if (bySourceId != null && matchedLocalIds.add(bySourceId.id)) {
        matchedLocalByPublicIndex[i] = bySourceId;
      } else {
        unmatchedPublicIndices.add(i);
      }
    }

    // Pass 2: Fallback by normalized front when sourceCardId is missing or stale
    // (e.g. legacy pre-v15 imports or older backends that regenerated _ids).
    final publicCardIds = publicFlashcards
        .map((c) => c.id)
        .where((id) => id.isNotEmpty)
        .toSet();
    final localFrontCounts = <String, int>{};
    final legacyLocalByFront = <String, Flashcard>{};
    for (final card in localFlashcards) {
      if (matchedLocalIds.contains(card.id)) continue;
      if (card.sourceCardId != null &&
          card.sourceCardId!.isNotEmpty &&
          publicCardIds.contains(card.sourceCardId)) {
        continue;
      }
      final key = normalizeFront(card.front);
      localFrontCounts[key] = (localFrontCounts[key] ?? 0) + 1;
      legacyLocalByFront[key] = card;
    }

    final publicFrontCounts = <String, int>{};
    for (final index in unmatchedPublicIndices) {
      final key = normalizeFront(publicFlashcards[index].front);
      publicFrontCounts[key] = (publicFrontCounts[key] ?? 0) + 1;
    }

    // Process each public flashcard
    for (var i = 0; i < publicFlashcards.length; i++) {
      final publicCard = publicFlashcards[i];
      final matchedBySource = matchedLocalByPublicIndex[i];

      if (matchedBySource != null) {
        // Update content, keep learning progress and sourceCardId
        final updatedCard = matchedBySource.copyWith(
          sourceCardId: publicCard.id,
          front: publicCard.front,
          frontPhonetic: publicCard.frontPhonetic,
          back: publicCard.back,
          example: publicCard.example,
          notes: publicCard.notes,
          tags: publicCard.tags,
        );
        await _flashcardRepository.updateFlashcard(updatedCard);
        checkSession();
        continue;
      }

      final frontKey = normalizeFront(publicCard.front);
      final localCount = localFrontCounts[frontKey] ?? 0;
      final publicCount = publicFrontCounts[frontKey] ?? 0;

      if (localCount == 1 && publicCount == 1) {
        // Unambiguous legacy match: update content, keep learning progress, backfill sourceCardId
        final existingCard = legacyLocalByFront[frontKey]!;
        final updatedCard = existingCard.copyWith(
          sourceCardId: publicCard.id,
          front: publicCard.front,
          frontPhonetic: publicCard.frontPhonetic,
          back: publicCard.back,
          example: publicCard.example,
          notes: publicCard.notes,
          tags: publicCard.tags,
        );
        await _flashcardRepository.updateFlashcard(updatedCard);
        checkSession();
      } else if (localCount == 0) {
        // Add new card
        final newCard = Flashcard(
          id: const Uuid().v4(),
          deckId: localDeckId,
          sourceCardId: publicCard.id,
          front: publicCard.front,
          frontPhonetic: publicCard.frontPhonetic,
          back: publicCard.back,
          example: publicCard.example,
          notes: publicCard.notes,
          tags: publicCard.tags,
        );
        await _flashcardRepository.createFlashcard(newCard);
        checkSession();
      }
      // Ambiguous homographs (localCount >= 1 and not 1-to-1) are left untouched
      // so existing FSRS progress is never attached to the wrong sense.
    }

    // Unmatched local cards (removed by author or ambiguous legacy cards) are kept as-is.

    // Update local deck metadata
    final localDeck = await _deckDao.getById(localDeckId);
    checkSession();
    if (localDeck != null) {
      final updatedDeck = localDeck.copyWith(
        name: publicDeck.name,
        description: publicDeck.description,
        linkedVersion: publicDeck.version,
      );
      await _deckRepository.updateDeck(updatedDeck);
      checkSession();
    }

    // Update the import link
    await _syncService.updateImportLink(
      linkId: link.id,
      newVersion: publicDeck.version,
    );
  }

  /// Unlink a deck from its public source
  Future<void> unlinkDeck(String localDeckId) async {
    final link = await _syncService.getImportLink(localDeckId);
    if (link == null) return;

    // Delete the link
    await _syncService.deleteImportLink(link.id);

    // Clear link fields only (safe partial update, preserves all other data)
    final localDeck = await _deckDao.getById(localDeckId);
    if (localDeck != null) {
      final clearedDeck = Deck.fromMap({
        ...localDeck.toMap(),
        'linked_public_deck_id': null,
        'linked_version': null,
        'updated_at': DateTime.now().toIso8601String(),
      });
      await _deckRepository.updateDeck(clearedDeck);
    } else {
      await _deckDao.updateFields(localDeckId, {
        'linked_public_deck_id': null,
        'linked_version': null,
      });
    }
  }

  // ===== Publish =====

  /// Publish a local deck to the public library
  /// [onImageProgress] callback for image upload progress
  Future<PublicDeck> publishDeck({
    required String localDeckId,
    required String categoryId,
    required List<String> tags,
    String? authorName,
    ImageProgressCallback? onImageProgress,
  }) async {
    // Get local deck and flashcards
    final deck = await _deckDao.getById(localDeckId);
    if (deck == null) {
      throw Exception('Deck not found');
    }

    final flashcards = await _flashcardDao.getByDeckId(localDeckId);

    // Collect all local image paths that need uploading
    final localImagePaths = <String>{};
    for (final f in flashcards) {
      final frontImg = f.effectiveFrontImageUrl;
      if (frontImg != null && CloudinaryService.isLocalPath(frontImg)) {
        localImagePaths.add(frontImg);
      }
      final backImg = f.backImageUrl;
      if (backImg != null && CloudinaryService.isLocalPath(backImg)) {
        localImagePaths.add(backImg);
      }
    }

    // Upload images to Cloudinary if any.
    Map<String, String?> uploadedUrls = {};
    if (localImagePaths.isNotEmpty) {
      uploadedUrls = await _uploadImagesToCloudinary(
        localImagePaths.toList(),
        onProgress: onImageProgress,
      );
    }

    // Helper to resolve image path to URL
    String? resolveImageUrl(String? path) {
      if (path == null || path.isEmpty) return null;
      if (CloudinaryService.isUrl(path)) return path;
      // Local path - check if uploaded
      return uploadedUrls[path];
    }

    // Convert flashcards to maps with image URLs
    final flashcardMaps = flashcards
        .map((f) => {
              'card_id': f.sourceCardId ?? f.id,
              'front': f.front,
              'front_phonetic': f.frontPhonetic,
              'back': f.back,
              'example': f.example,
              'notes': f.notes,
              'tags': f.tags,
              'front_image_url': resolveImageUrl(f.effectiveFrontImageUrl),
              'back_image_url': resolveImageUrl(f.backImageUrl),
              'share_image': f.shareImage,
            })
        .toList();

    // Upload deck cover image if local
    String? deckImageUrl;
    if (deck.imagePath != null && deck.imagePath!.isNotEmpty) {
      if (CloudinaryService.isUrl(deck.imagePath!)) {
        deckImageUrl = deck.imagePath;
      } else if (CloudinaryService.isLocalPath(deck.imagePath!)) {
        final uploaded = await _uploadImagesToCloudinary(
          [deck.imagePath!],
        );
        deckImageUrl = uploaded[deck.imagePath!];
      }
    }

    // Build front/back fields string from deck
    final frontFieldsStr = deck.frontFields.map((f) => f.name).join(',');
    final backFieldsStr = deck.backFields.map((f) => f.name).join(',');

    // Publish to library
    final publicDeck = await _libraryService.publishDeck(
      localDeckId: localDeckId,
      name: deck.name,
      description: deck.description,
      sourceLanguage: deck.sourceLanguage,
      targetLanguage: deck.targetLanguage,
      categoryId: categoryId,
      tags: tags,
      flashcards: flashcardMaps,
      imageUrl: deckImageUrl,
      frontFields: frontFieldsStr,
      backFields: backFieldsStr,
      authorName: authorName,
      imageDisplayMode: deck.imageDisplayMode.name,
      showBackFirst: deck.showBackFirst,
    );

    // Update local deck with published info
    final updatedDeck = deck.copyWith(
      isPublished: true,
      publishedDeckId: publicDeck.id,
    );
    await _deckRepository.updateDeck(updatedDeck);

    return publicDeck;
  }

  /// Update a published deck
  /// [onImageProgress] callback for image upload progress
  Future<void> updatePublishedDeck({
    required String localDeckId,
    String? categoryId,
    List<String>? tags,
    bool updateCards = true,
    ImageProgressCallback? onImageProgress,
  }) async {
    final deck = await _deckDao.getById(localDeckId);
    if (deck == null || deck.publishedDeckId == null) {
      throw Exception('Deck not found or not published');
    }

    List<Map<String, dynamic>>? flashcardMaps;
    if (updateCards) {
      final flashcards = await _flashcardDao.getByDeckId(localDeckId);

      // Collect local image paths
      final localImagePaths = <String>{};
      for (final f in flashcards) {
        final frontImg = f.effectiveFrontImageUrl;
        if (frontImg != null && CloudinaryService.isLocalPath(frontImg)) {
          localImagePaths.add(frontImg);
        }
        final backImg = f.backImageUrl;
        if (backImg != null && CloudinaryService.isLocalPath(backImg)) {
          localImagePaths.add(backImg);
        }
      }

      // Upload images to Backblaze B2.
      Map<String, String?> uploadedUrls = {};
      if (localImagePaths.isNotEmpty) {
        uploadedUrls = await _uploadImagesToCloudinary(
          localImagePaths.toList(),
          onProgress: onImageProgress,
        );
      }

      String? resolveImageUrl(String? path) {
        if (path == null || path.isEmpty) return null;
        if (CloudinaryService.isUrl(path)) return path;
        return uploadedUrls[path];
      }

      flashcardMaps = flashcards
          .map((f) => {
                'card_id': f.sourceCardId ?? f.id,
                'front': f.front,
                'front_phonetic': f.frontPhonetic,
                'back': f.back,
                'example': f.example,
                'notes': f.notes,
                'tags': f.tags,
                'front_image_url': resolveImageUrl(f.effectiveFrontImageUrl),
                'back_image_url': resolveImageUrl(f.backImageUrl),
                'share_image': f.shareImage,
              })
          .toList();
    }

    // Upload deck cover image if local
    String? deckImageUrl;
    if (deck.imagePath != null && deck.imagePath!.isNotEmpty) {
      if (CloudinaryService.isUrl(deck.imagePath!)) {
        deckImageUrl = deck.imagePath;
      } else if (CloudinaryService.isLocalPath(deck.imagePath!)) {
        final uploaded = await _uploadImagesToCloudinary(
          [deck.imagePath!],
        );
        deckImageUrl = uploaded[deck.imagePath!];
      }
    }

    final frontFieldsStr = deck.frontFields.map((f) => f.name).join(',');
    final backFieldsStr = deck.backFields.map((f) => f.name).join(',');

    await _libraryService.updatePublishedDeck(
      publicDeckId: deck.publishedDeckId!,
      name: deck.name,
      description: deck.description,
      categoryId: categoryId,
      tags: tags,
      flashcards: flashcardMaps,
      imageUrl: deckImageUrl,
      frontFields: frontFieldsStr,
      backFields: backFieldsStr,
      imageDisplayMode: deck.imageDisplayMode.name,
      showBackFirst: deck.showBackFirst,
    );
  }

  /// Unpublish a deck
  Future<void> unpublishDeck(String localDeckId) async {
    final deck = await _deckDao.getById(localDeckId);
    if (deck == null || deck.publishedDeckId == null) {
      throw Exception('Deck not found or not published');
    }

    await _libraryService.unpublishDeck(deck.publishedDeckId!);

    // Update only publish-related fields (safe partial update)
    final clearedDeck = Deck.fromMap({
      ...deck.toMap(),
      'is_published': 0,
      'published_deck_id': null,
      'updated_at': DateTime.now().toIso8601String(),
    });
    await _deckRepository.updateDeck(clearedDeck);
  }

  /// Unpublish a deck by public deck ID (used from library screen)
  Future<void> unpublishByPublicId(String publicDeckId) async {
    await _libraryService.unpublishDeck(publicDeckId);

    // Find and update local deck (safe partial update - only publish fields)
    final localDecks = await _deckDao.getAll();
    final localDeck =
        localDecks.where((d) => d.publishedDeckId == publicDeckId).firstOrNull;
    if (localDeck != null) {
      final clearedDeck = Deck.fromMap({
        ...localDeck.toMap(),
        'is_published': 0,
        'published_deck_id': null,
        'updated_at': DateTime.now().toIso8601String(),
      });
      await _deckRepository.updateDeck(clearedDeck);
    }
  }

  /// Get decks published by the current user
  Future<List<PublicDeck>> getMyPublishedDecks() =>
      _libraryService.getMyPublishedDecks();

  // ===== Rating =====

  /// Rate a public deck
  Future<DeckRating> rateDeck({
    required String publicDeckId,
    required int rating,
    String? review,
    String? nickname,
  }) =>
      _ratingService.rateDeck(
        publicDeckId: publicDeckId,
        rating: rating,
        review: review,
        nickname: nickname,
      );

  /// Get user's rating for a deck
  Future<DeckRating?> getUserRating(String publicDeckId) =>
      _ratingService.getUserRating(publicDeckId);

  /// Get all ratings for a deck
  Future<List<DeckRating>> getDeckRatings(String publicDeckId,
          {int limit = 20}) =>
      _ratingService.getDeckRatings(publicDeckId, limit: limit);

  /// Delete user's rating
  Future<void> deleteRating(String publicDeckId) =>
      _ratingService.deleteRating(publicDeckId);

  // ===== Notifications =====

  /// Get unread sync notifications
  Future<List<SyncNotification>> getUnreadNotifications() =>
      _syncService.getUnreadNotifications();

  /// Get all notifications
  Future<List<SyncNotification>> getAllNotifications({int limit = 50}) =>
      _syncService.getAllNotifications(limit: limit);

  /// Mark notification as read
  Future<void> markNotificationRead(String notificationId) =>
      _syncService.markNotificationRead(notificationId);

  /// Mark all notifications as read
  Future<void> markAllNotificationsRead() =>
      _syncService.markAllNotificationsRead();

  Future<Map<String, String?>> _uploadImagesToCloudinary(
    List<String> paths, {
    ImageProgressCallback? onProgress,
  }) async {
    if (flutter.kIsWeb) return const {};
    final result = <String, String?>{};
    var completed = 0;
    var failed = 0;

    for (final path in paths) {
      String pathToUpload = path;
      try {
        try {
          final file = File(path);
          if (await file.exists() && await file.length() > 250 * 1024) {
            // Pre-compress large local images (over 250KB) to maxWidth 800 before upload
            final compressed =
                await _imageService.saveImageLocally(path, maxWidth: 800);
            if (compressed != null) {
              pathToUpload = compressed;
            }
          }
        } catch (e) {
          flutter.debugPrint(
              'PublicLibraryRepository: Error optimizing image before upload: $e');
        }

        final uploadResult =
            await _cloudinaryService.uploadImage(pathToUpload);
        final url = uploadResult.success ? uploadResult.url : null;
        result[path] = url;
        completed++;
        if (url == null) failed++;
        onProgress?.call(completed, paths.length, failed);
      } finally {
        if (pathToUpload != path) {
          await _imageService.deleteImage(pathToUpload);
        }
      }
    }

    return result;
  }
}
