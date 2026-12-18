import 'package:flutter/foundation.dart';
import '../../data/auth/alpha_auth_session.dart';
import '../../data/models/imported_deck_link.dart';
import '../../data/models/sync_notification.dart';
import '../../data/models/sync_queue_item.dart';
import '../../data/models/public_deck.dart';
import '../../data/repositories/public_library_repository.dart';
import '../../data/services/sync_queue_service.dart';

/// State for sync operations
enum SyncState {
  idle,
  checking,
  syncing,
  success,
  error,
}

/// Update info for a linked deck
class DeckUpdate {
  final ImportedDeckLink link;
  final PublicDeck publicDeck;
  final int cardsDiff;

  DeckUpdate({
    required this.link,
    required this.publicDeck,
  }) : cardsDiff = publicDeck.cardCount - 0; // Would need to fetch local count

  int get versionsBehind => publicDeck.version - link.importedVersion;
}

/// Provider for sync management
class SyncProvider extends ChangeNotifier {
  final PublicLibraryRepository _repository;
  final SyncQueueService _syncQueueService;

  SyncProvider(
      {PublicLibraryRepository? repository, SyncQueueService? syncQueueService})
      : _repository = repository ?? PublicLibraryRepository(),
        _syncQueueService = syncQueueService ?? SyncQueueService();

  static const Duration drainDebounceDuration = Duration(seconds: 5);

  // State
  SyncState _state = SyncState.idle;
  List<DeckUpdate> _availableUpdates = [];
  List<SyncNotification> _notifications = [];
  int _unreadCount = 0;
  String? _error;
  String? _syncingDeckId;
  int _pendingQueueCount = 0;
  List<SyncQueueItem> _quarantinedItems = [];
  String? _lastSyncError;
  bool _isDrainingQueue = false;
  DateTime? _lastDrainAttemptAt;

  // Getters
  SyncState get state => _state;
  List<DeckUpdate> get availableUpdates => _availableUpdates;
  List<SyncNotification> get notifications => _notifications;
  int get unreadCount => _unreadCount;
  bool get hasUpdates => _availableUpdates.isNotEmpty;
  String? get error => _error;
  String? get syncingDeckId => _syncingDeckId;
  bool get isChecking => _state == SyncState.checking;
  bool get isSyncing => _state == SyncState.syncing;
  int get pendingQueueCount => _pendingQueueCount;
  List<SyncQueueItem> get quarantinedItems =>
      List.unmodifiable(_quarantinedItems);
  int get quarantinedCount => _quarantinedItems.length;
  String? get lastSyncError => _lastSyncError;
  bool get isDrainingQueue => _isDrainingQueue;

  /// Refresh local offline queue pending and quarantined counts for current owner.
  Future<void> refreshQueueHealth() async {
    if (kIsWeb || !AlphaAuthSession().isAuthenticated) {
      if (_pendingQueueCount != 0 ||
          _quarantinedItems.isNotEmpty ||
          _lastSyncError != null) {
        _pendingQueueCount = 0;
        _quarantinedItems = [];
        _lastSyncError = null;
        notifyListeners();
      }
      return;
    }

    try {
      _pendingQueueCount = await _syncQueueService.getPendingCount();
      _quarantinedItems = await _syncQueueService.getQuarantinedItems();
      if (_pendingQueueCount == 0 && _quarantinedItems.isEmpty) {
        _lastSyncError = null;
      }
      notifyListeners();
    } catch (e) {
      debugPrint('Error refreshing sync queue health: $e');
    }
  }

  /// Drain pending offline queue items (debounced unless [force] is true).
  Future<SyncDrainSummary?> drainPendingQueue({bool force = false}) async {
    if (kIsWeb || !AlphaAuthSession().isAuthenticated) {
      await refreshQueueHealth();
      return null;
    }
    if (_isDrainingQueue) return null;

    final now = DateTime.now();
    if (!force &&
        _lastDrainAttemptAt != null &&
        now.difference(_lastDrainAttemptAt!) < drainDebounceDuration) {
      return null;
    }
    _lastDrainAttemptAt = now;
    _isDrainingQueue = true;
    notifyListeners();

    try {
      final summary = await _syncQueueService.syncPendingItems();
      _applyDrainSummary(summary);
      await _reloadQuarantinedItemsQuietly();
      return summary;
    } catch (e) {
      _lastSyncError = e.toString();
      debugPrint('SyncQueue drain failed: $e');
      return null;
    } finally {
      _isDrainingQueue = false;
      notifyListeners();
    }
  }

  /// Retry a previously quarantined item and immediately trigger a forced drain.
  Future<void> retryQuarantinedItem(String id) async {
    if (kIsWeb) return;
    await _syncQueueService.retryQuarantinedItem(id);
    await refreshQueueHealth();
    await drainPendingQueue(force: true);
  }

  /// Permanently discard a quarantined item from the local queue.
  Future<void> discardQuarantinedItem(String id) async {
    if (kIsWeb) return;
    await _syncQueueService.discardQuarantinedItem(id);
    await refreshQueueHealth();
  }

  void _applyDrainSummary(SyncDrainSummary summary) {
    _pendingQueueCount = summary.remainingPendingCount;
    _lastSyncError = summary.lastError;
  }

  Future<void> _reloadQuarantinedItemsQuietly() async {
    if (kIsWeb || !AlphaAuthSession().isAuthenticated) {
      _quarantinedItems = [];
      return;
    }
    try {
      _quarantinedItems = await _syncQueueService.getQuarantinedItems();
    } catch (e) {
      debugPrint('Error loading quarantined sync items: $e');
    }
  }

  /// Check for updates on all imported decks
  Future<void> checkForUpdates({bool drainQueue = true}) async {
    _state = SyncState.checking;
    _error = null;
    notifyListeners();

    try {
      // Opportunistically push offline changes when checking for updates
      if (drainQueue) {
        try {
          final summary = await _syncQueueService.syncPendingItems();
          _applyDrainSummary(summary);
          await _reloadQuarantinedItemsQuietly();
        } catch (e) {
          debugPrint('SyncQueue push failed during check: $e');
        }
      }

      final updates = await _repository.checkForUpdates();
      _availableUpdates = updates
          .map((u) => DeckUpdate(link: u.link, publicDeck: u.deck))
          .toList();

      _state = SyncState.idle;
    } catch (e) {
      _error = e.toString();
      _state = SyncState.error;
    }

    notifyListeners();
  }

  /// Load notifications
  Future<void> loadNotifications() async {
    try {
      _notifications = await _repository.getAllNotifications();
      _unreadCount = _notifications.where((n) => !n.isRead).length;
      notifyListeners();
    } catch (e) {
      debugPrint('Error loading notifications: $e');
    }
  }

  /// Check if a specific deck has updates
  bool hasUpdateForDeck(String localDeckId) {
    return _availableUpdates.any((u) => u.link.localDeckId == localDeckId);
  }

  /// Get update for a specific deck
  DeckUpdate? getUpdateForDeck(String localDeckId) {
    try {
      return _availableUpdates.firstWhere(
        (u) => u.link.localDeckId == localDeckId,
      );
    } catch (_) {
      return null;
    }
  }

  /// Sync a specific deck
  Future<bool> syncDeck(String localDeckId) async {
    _state = SyncState.syncing;
    _syncingDeckId = localDeckId;
    _error = null;
    notifyListeners();

    try {
      await _repository.syncDeck(localDeckId);

      // Remove from available updates
      _availableUpdates = _availableUpdates
          .where((u) => u.link.localDeckId != localDeckId)
          .toList();

      _state = SyncState.success;
      _syncingDeckId = null;
      notifyListeners();
      return true;
    } catch (e) {
      _error = e.toString();
      _state = SyncState.error;
      _syncingDeckId = null;
      notifyListeners();
      return false;
    }
  }

  /// Sync all decks with available updates and push pending queue
  Future<void> syncAll() async {
    _state = SyncState.syncing;
    _error = null;
    notifyListeners();

    // Push local offline changes first
    try {
      final summary = await _syncQueueService.syncPendingItems();
      _applyDrainSummary(summary);
      await _reloadQuarantinedItemsQuietly();
    } catch (e) {
      debugPrint('SyncQueue push failed: $e');
      // We might still want to continue to pull down updates
    }

    final toSync = List<DeckUpdate>.from(_availableUpdates);
    final errors = <String>[];

    for (final update in toSync) {
      _syncingDeckId = update.link.localDeckId;
      notifyListeners();

      try {
        await _repository.syncDeck(update.link.localDeckId);
        _availableUpdates = _availableUpdates
            .where((u) => u.link.localDeckId != update.link.localDeckId)
            .toList();
      } catch (e) {
        errors.add('${update.publicDeck.name}: $e');
      }
    }

    _syncingDeckId = null;

    if (errors.isEmpty) {
      _state = SyncState.success;
    } else {
      _error = 'Some syncs failed:\n${errors.join('\n')}';
      _state = SyncState.error;
    }

    notifyListeners();
  }

  /// Unlink a deck from its public source
  Future<void> unlinkDeck(String localDeckId) async {
    try {
      await _repository.unlinkDeck(localDeckId);

      // Remove from available updates
      _availableUpdates = _availableUpdates
          .where((u) => u.link.localDeckId != localDeckId)
          .toList();

      notifyListeners();
    } catch (e) {
      _error = e.toString();
      notifyListeners();
    }
  }

  /// Mark notification as read
  Future<void> markNotificationRead(String notificationId) async {
    try {
      await _repository.markNotificationRead(notificationId);

      // Update local state
      _notifications = _notifications.map((n) {
        if (n.id == notificationId) {
          return n.copyWith(isRead: true);
        }
        return n;
      }).toList();

      _unreadCount = _notifications.where((n) => !n.isRead).length;
      notifyListeners();
    } catch (e) {
      debugPrint('Error marking notification read: $e');
    }
  }

  /// Mark all notifications as read
  Future<void> markAllNotificationsRead() async {
    try {
      await _repository.markAllNotificationsRead();

      _notifications =
          _notifications.map((n) => n.copyWith(isRead: true)).toList();
      _unreadCount = 0;
      notifyListeners();
    } catch (e) {
      debugPrint('Error marking all notifications read: $e');
    }
  }

  /// Get import link for a deck
  Future<ImportedDeckLink?> getImportLink(String localDeckId) =>
      _repository.getImportLink(localDeckId);

  /// Remove any cached update state for a deleted local deck
  void clearIfDeck(String localDeckId) {
    final next = _availableUpdates
        .where((u) => u.link.localDeckId != localDeckId)
        .toList();
    if (next.length != _availableUpdates.length) {
      _availableUpdates = next;
      notifyListeners();
    }
  }

  /// Clear error
  void clearError() {
    _error = null;
    _state = SyncState.idle;
    notifyListeners();
  }
}
