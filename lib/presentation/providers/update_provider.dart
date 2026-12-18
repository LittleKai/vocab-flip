import 'dart:io';
import 'package:flutter/foundation.dart';
import 'package:url_launcher/url_launcher.dart';
import '../../data/models/app_version.dart';
import '../../data/repositories/update_repository.dart';
import '../../data/services/update_download_service.dart';
import '../../data/services/update_install_service.dart';
import '../../data/local/preferences/app_preferences.dart';

const _vocabReleaseMetadataUrl =
    'https://cdn.giaiphapsangtao.com/file/alpha-studio/vocabflip-app/version.json';
const _vocabDownloadPageUrl = 'https://giaiphapsangtao.com/studio/vocab';

/// State for the update process
enum UpdateState {
  idle,
  checking,
  updateAvailable,
  downloading,
  extracting,
  installing,
  error,
}

/// Provider for managing app updates
class UpdateProvider extends ChangeNotifier {
  late UpdateRepository _repository;
  late AppPreferences _preferences;
  final UpdateInstallService _installService;
  final UpdateRepository? _injectedRepository;
  final void Function(int code) _exitProcess;
  bool _initialized = false;

  UpdateProvider({
    UpdateInstallService? installService,
    UpdateRepository? repository,
    void Function(int code)? exitProcess,
  })  : _installService = installService ?? UpdateInstallService(),
        _injectedRepository = repository,
        _exitProcess = exitProcess ?? exit;

  UpdateState _state = UpdateState.idle;
  AppVersion? _availableUpdate;
  DownloadProgress? _downloadProgress;
  String? _error;
  String? _downloadedFilePath;
  String? _extractedPath;

  // Getters
  UpdateState get state => _state;
  AppVersion? get availableUpdate => _availableUpdate;
  DownloadProgress? get downloadProgress => _downloadProgress;
  String? get error => _error;
  bool get isChecking => _state == UpdateState.checking;
  bool get isDownloading => _state == UpdateState.downloading;
  bool get isExtracting => _state == UpdateState.extracting;
  bool get isInstalling => _state == UpdateState.installing;
  bool get hasUpdate => _availableUpdate != null;
  bool get hasError => _state == UpdateState.error;

  String _currentVersion = '...';

  String get currentVersion => _currentVersion;

  /// Whether the platform supports auto-check for updates
  /// Windows: full auto-update (download + install)
  /// Android: check + notify (open download link)
  bool get isAutoUpdateSupported {
    if (kIsWeb) return false;
    return Platform.isWindows || Platform.isAndroid;
  }

  String get releasesUrl => _vocabDownloadPageUrl;

  /// Open the Studio download page in browser (for platforms without auto-update)
  Future<void> openReleasesPage() async {
    final uri = Uri.parse(releasesUrl);
    if (await canLaunchUrl(uri)) {
      await launchUrl(uri, mode: LaunchMode.externalApplication);
    }
  }

  bool get autoCheckUpdates =>
      _initialized ? _preferences.autoCheckUpdates : true;

  /// Initialize with preferences (idempotent - safe to call multiple times)
  Future<void> init(AppPreferences preferences) async {
    if (_initialized) return; // Already initialized

    _preferences = preferences;
    _repository = _injectedRepository ??
        UpdateRepository(
          metadataUrl: _vocabReleaseMetadataUrl,
          preferences: preferences,
          installService: _installService,
        );

    // Load current version from package info
    _currentVersion = await UpdateRepository.getCurrentVersion();
    debugPrint('UpdateProvider: Initialized with version $_currentVersion');

    _initialized = true;
    notifyListeners();
  }

  /// Check if should auto-check on startup
  bool get shouldAutoCheckOnStartup {
    if (!_initialized) return false;
    if (!isAutoUpdateSupported) return false;
    return autoCheckUpdates;
  }

  /// Set auto-check preference
  Future<void> setAutoCheckUpdates(bool value) async {
    if (!_initialized) return;
    await _preferences.setAutoCheckUpdates(value);
    notifyListeners();
  }

  /// Check for updates
  Future<void> checkForUpdates({bool silent = false, bool isAutoCheck = false}) async {
    if (!_initialized) return;
    if (_state == UpdateState.checking) return;

    _state = UpdateState.checking;
    _error = null;
    if (!silent) notifyListeners();

    try {
      _availableUpdate = await _repository.checkForUpdates(isAutoCheck: isAutoCheck);

      if (_availableUpdate != null) {
        _state = UpdateState.updateAvailable;
      } else {
        _state = UpdateState.idle;
      }
    } catch (e) {
      _state = UpdateState.error;
      _error = e.toString();
    }

    notifyListeners();
  }

  /// Download the update
  Future<bool> downloadUpdate() async {
    if (!_initialized) return false;
    if (_availableUpdate == null) return false;
    if (_state == UpdateState.downloading) return false;

    if (_availableUpdate!.downloadUrl.isEmpty) {
      _state = UpdateState.error;
      _error = 'No trusted update download URL available';
      notifyListeners();
      return false;
    }

    _state = UpdateState.downloading;
    _downloadProgress = null;
    _error = null;
    notifyListeners();

    try {
      _downloadedFilePath = await _repository.downloadUpdate(
        _availableUpdate!,
        onProgress: (progress) {
          _downloadProgress = progress;
          notifyListeners();
        },
        onError: (error) {
          _error = error;
        },
      );

      if (_downloadedFilePath != null) {
        // Proceed to extraction
        return await _extractUpdate();
      } else {
        _state = UpdateState.error;
        _error ??= 'Download failed';
        notifyListeners();
        return false;
      }
    } catch (e) {
      _state = UpdateState.error;
      _error = e.toString();
      notifyListeners();
      return false;
    }
  }

  /// Extract and verify the downloaded update (pre-extraction SHA-256 + Zip-Slip + runtime check)
  Future<bool> _extractUpdate() async {
    if (_downloadedFilePath == null) return false;

    _state = UpdateState.extracting;
    notifyListeners();

    try {
      _extractedPath = await _installService.extractUpdate(
        _downloadedFilePath!,
        expectedSha256: _availableUpdate?.sha256,
        requireDigest: true,
      );

      if (_extractedPath == null) {
        _state = UpdateState.error;
        _error = 'Failed to verify or extract update package';
        await _repository.cleanup();
        notifyListeners();
        return false;
      }

      // Verify the extracted staging payload
      final isValid = await _repository.verifyUpdate(_extractedPath!);
      if (!isValid) {
        _state = UpdateState.error;
        _error = 'Update verification failed';
        await _repository.cleanup();
        notifyListeners();
        return false;
      }

      return true;
    } catch (e) {
      _state = UpdateState.error;
      _error = e.toString();
      notifyListeners();
      return false;
    }
  }

  /// Install the update and restart
  Future<bool> installAndRestart() async {
    if (!_initialized) return false;
    if (_extractedPath == null) return false;

    _state = UpdateState.installing;
    _error = null;
    notifyListeners();

    try {
      // Pre-exit write permission check: abort cleanly without exiting if unwritable
      final isWritable = await _installService.canWriteToAppDirectory();
      if (!isWritable) {
        _state = UpdateState.error;
        _error =
            'Cannot write to application directory. Please run as administrator or reinstall in a writable folder.';
        notifyListeners();
        return false;
      }

      final success = await _repository.installAndRestart(_extractedPath!);

      if (success) {
        // Exit the app - the update script will restart it
        _exitProcess(0);
        return true;
      } else {
        _state = UpdateState.error;
        _error = 'Failed to install update';
        notifyListeners();
        return false;
      }
    } catch (e) {
      _state = UpdateState.error;
      _error = e.toString();
      notifyListeners();
      return false;
    }
  }

  /// Skip this version
  Future<void> skipVersion() async {
    if (!_initialized) return;
    if (_availableUpdate == null) return;

    await _repository.skipVersion(_availableUpdate!.version);
    _availableUpdate = null;
    _state = UpdateState.idle;
    notifyListeners();
  }

  /// Dismiss the update (for later)
  void dismissUpdate() {
    _state = UpdateState.idle;
    // Keep _availableUpdate so we can show it again if user checks manually
    notifyListeners();
  }

  /// Reset state after error
  void resetState() {
    _state = UpdateState.idle;
    _error = null;
    _downloadProgress = null;
    _downloadedFilePath = null;
    _extractedPath = null;
    notifyListeners();
  }

  /// Cleanup downloaded files
  Future<void> cleanup() async {
    if (!_initialized) return;
    await _repository.cleanup();
  }

  @override
  void dispose() {
    if (_initialized) {
      _repository.dispose();
    }
    super.dispose();
  }
}
