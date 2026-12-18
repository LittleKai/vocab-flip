import 'dart:io';
import 'package:archive/archive.dart';
import 'package:crypto/crypto.dart';
import 'package:flutter/foundation.dart';
import 'package:path/path.dart' as path;
import '../models/app_version.dart';

/// Service to verify, extract, and install updates (Windows only).
class UpdateInstallService {
  static final RegExp _unsafeBatchChars = RegExp(r'[\r\n"&|<>%^!]');
  static final RegExp _windowsDrivePrefix = RegExp(r'^[a-zA-Z]:');
  static final RegExp _windowsDriveRoot = RegExp(r'^[a-zA-Z]:\\?$');

  /// Check if the current platform supports in-app updates.
  static bool get isSupported {
    if (kIsWeb) return false;
    return Platform.isWindows;
  }

  /// Get the current application directory.
  static String get appDirectory {
    if (!kIsWeb && Platform.isWindows) {
      return path.dirname(Platform.resolvedExecutable);
    }
    return '';
  }

  /// Computes the lowercase hex SHA-256 digest of [filePath].
  static Future<String> computeFileSha256(String filePath) async {
    final file = File(filePath);
    final digest = await sha256.bind(file.openRead()).first;
    return digest.toString().toLowerCase();
  }

  /// Verifies that [filePath] matches [expectedSha256] (case-insensitive).
  static Future<bool> verifyFileSha256(
    String filePath,
    String expectedSha256,
  ) async {
    final normalized = expectedSha256.trim().toLowerCase();
    if (!isValidSha256Hex(normalized)) return false;
    final file = File(filePath);
    if (!await file.exists()) return false;
    final actual = await computeFileSha256(filePath);
    return actual == normalized;
  }

  /// Resolves [entryName] strictly inside [extractDir], returning null if the
  /// archive path attempts Zip-Slip traversal, absolute paths, drive letters,
  /// or null bytes.
  static String? resolveSafeArchiveEntryPath(
    String extractDir,
    String entryName,
  ) {
    if (entryName.isEmpty || entryName.contains('\x00')) {
      return null;
    }
    if (entryName.startsWith('/') ||
        entryName.startsWith('\\') ||
        _windowsDrivePrefix.hasMatch(entryName)) {
      return null;
    }

    final rawSegments = entryName.split(RegExp(r'[/\\]'));
    final cleanSegments = <String>[];
    for (final segment in rawSegments) {
      if (segment.isEmpty) continue;
      if (segment == '..' || segment == '.' || segment.contains(':')) {
        return null;
      }
      cleanSegments.add(segment);
    }

    if (cleanSegments.isEmpty) {
      return null;
    }

    final canonicalRoot = path.canonicalize(extractDir);
    final canonicalTarget =
        path.canonicalize(path.joinAll([canonicalRoot, ...cleanSegments]));

    if (!path.isWithin(canonicalRoot, canonicalTarget)) {
      return null;
    }

    return canonicalTarget;
  }

  /// Checks whether [targetAppDir] (defaults to [appDirectory]) is writable by
  /// creating and immediately deleting a temporary probe file.
  Future<bool> canWriteToAppDirectory([String? targetAppDir]) async {
    final dirPath = targetAppDir ?? appDirectory;
    if (dirPath.isEmpty) return false;

    try {
      final dir = Directory(dirPath);
      if (!await dir.exists()) return false;

      final probeName =
          '.vocabflip_write_probe_${pid}_${DateTime.now().microsecondsSinceEpoch}.tmp';
      final probeFile = File(path.join(dirPath, probeName));
      await probeFile.writeAsString('probe', flush: true);
      if (await probeFile.exists()) {
        await probeFile.delete();
      }
      return true;
    } catch (e) {
      debugPrint(
          'UpdateInstallService: App directory is not writable ($dirPath): $e');
      return false;
    }
  }

  /// Extract update ZIP to a temporary staging location.
  ///
  /// Pre-extraction SHA-256 verification:
  /// - When [expectedSha256] is provided (non-empty), it must be a valid 64-char
  ///   hex digest and match the downloaded ZIP's computed SHA-256 (case-insensitive),
  ///   failing closed before extraction on any mismatch or malformed digest.
  /// - When [expectedSha256] is omitted/empty:
  ///   - If [requireDigest] is `true`, fails closed immediately.
  ///   - If [requireDigest] is `false` (default for backward-compatibility with
  ///     legacy v1.2.7 manifests that predate `assets[].sha256`), proceeds with
  ///     a warning log.
  ///
  /// Returns the extraction path, or null if verification or extraction fails.
  Future<String?> extractUpdate(
    String zipPath, {
    String? expectedSha256,
    bool requireDigest = false,
  }) async {
    if (!isSupported) return null;

    Directory? createdDirectory;
    try {
      final zipFile = File(zipPath);
      if (!await zipFile.exists()) {
        debugPrint('UpdateInstallService: ZIP file not found: $zipPath');
        return null;
      }

      // Pre-extraction SHA-256 verification
      final trimmedExpected = expectedSha256?.trim();
      if (trimmedExpected != null && trimmedExpected.isNotEmpty) {
        if (!isValidSha256Hex(trimmedExpected)) {
          debugPrint('UpdateInstallService: Invalid expected SHA-256 format');
          return null;
        }
        final actualSha256 = await computeFileSha256(zipPath);
        if (actualSha256 != trimmedExpected.toLowerCase()) {
          debugPrint(
            'UpdateInstallService: SHA-256 mismatch (expected ${trimmedExpected.toLowerCase()}, got $actualSha256)',
          );
          return null;
        }
      } else if (requireDigest) {
        debugPrint(
          'UpdateInstallService: Missing required SHA-256 digest for update package',
        );
        return null;
      } else {
        debugPrint(
          'UpdateInstallService: No SHA-256 digest in manifest (legacy v1.2.7 compatibility mode)',
        );
      }

      final bytes = await zipFile.readAsBytes();
      final archive = ZipDecoder().decodeBytes(bytes);

      // Extract to sibling staging directory of ZIP
      final extractDir = path.join(
        path.dirname(zipPath),
        'extracted_${DateTime.now().millisecondsSinceEpoch}',
      );

      final directory = Directory(extractDir);
      if (await directory.exists()) {
        await directory.delete(recursive: true);
      }
      await directory.create(recursive: true);
      createdDirectory = directory;

      for (final file in archive) {
        if (file.isSymbolicLink) {
          throw FileSystemException(
            'Symbolic links are not permitted in update archive',
            file.name,
          );
        }

        final targetPath = resolveSafeArchiveEntryPath(extractDir, file.name);
        if (targetPath == null) {
          throw FileSystemException('Invalid archive entry path', file.name);
        }

        if (file.isFile) {
          final data = file.content as List<int>;
          final outFile = File(targetPath);
          await outFile.create(recursive: true);
          await outFile.writeAsBytes(data);
        } else {
          await Directory(targetPath).create(recursive: true);
        }
      }

      debugPrint('UpdateInstallService: Extracted to $extractDir');
      return extractDir;
    } catch (e) {
      debugPrint('UpdateInstallService: Extract error: $e');
      if (createdDirectory != null && await createdDirectory.exists()) {
        await createdDirectory.delete(recursive: true);
      }
      return null;
    }
  }

  /// Resolves the actual staging root inside [extractedPath], unwrapping a
  /// single nested top-level directory if present.
  static Future<String> resolveStagingRoot(String extractedPath) async {
    final extractedDir = Directory(extractedPath);
    final entries = await extractedDir.list().toList();
    if (entries.length == 1 && entries.first is Directory) {
      return entries.first.path;
    }
    return extractedPath;
  }

  static String _sanitizeBatchPath(String rawPath, String label,
      {bool allowDriveRoot = false}) {
    final trimmed = rawPath.trim();
    if (trimmed.isEmpty) {
      throw ArgumentError.value(rawPath, label, 'Path must not be empty');
    }
    if (_unsafeBatchChars.hasMatch(trimmed)) {
      throw ArgumentError.value(
        rawPath,
        label,
        'Path contains unsafe batch characters',
      );
    }
    var normalized = trimmed.replaceAll('/', '\\');
    while (normalized.length > 3 && normalized.endsWith('\\')) {
      normalized = normalized.substring(0, normalized.length - 1);
    }
    if (!allowDriveRoot && _windowsDriveRoot.hasMatch(normalized)) {
      throw ArgumentError.value(
        rawPath,
        label,
        'Refusing to target a drive root directory',
      );
    }
    return normalized;
  }

  /// Pure, deterministic builder for the Windows update installer batch script.
  ///
  /// The generated script:
  /// 1. Validates staging source & target app directory paths safely.
  /// 2. Waits for the running executable to close.
  /// 3. Backs up the existing live installation to `<appDir>_backup_<ts>`
  ///    (aborting and relaunching the old executable immediately if backup fails).
  /// 4. Copies staged new files into `<appDir>`.
  /// 5. On copy failure (`ERRORLEVEL != 0`), restores `<appDir>` from backup,
  ///    logs the failure to `%TEMP%\vocabflip_update.log`, cleans up staging,
  ///    and relaunches the original executable.
  /// 6. On success, removes backup & staging folders and launches the updated exe.
  static String buildInstallBatchScript({
    required String sourceDir,
    required String appDir,
    required String exePath,
    required String extractedPath,
    String? backupDir,
    String? logPath,
    int? timestampMs,
  }) {
    final safeSource = _sanitizeBatchPath(sourceDir, 'sourceDir');
    final safeAppDir = _sanitizeBatchPath(appDir, 'appDir');
    final safeExePath = _sanitizeBatchPath(exePath, 'exePath');
    final safeExtracted = _sanitizeBatchPath(extractedPath, 'extractedPath');

    final exeName = path.windows.basename(safeExePath);
    if (exeName.isEmpty || _unsafeBatchChars.hasMatch(exeName)) {
      throw ArgumentError.value(exePath, 'exePath', 'Invalid executable name');
    }

    if (safeSource.toLowerCase() == safeAppDir.toLowerCase()) {
      throw ArgumentError('sourceDir and appDir must not be identical');
    }

    final ts = timestampMs ?? DateTime.now().millisecondsSinceEpoch;
    final safeBackup = _sanitizeBatchPath(
      backupDir ?? '${safeAppDir}_backup_$ts',
      'backupDir',
    );
    if (safeBackup.toLowerCase() == safeAppDir.toLowerCase()) {
      throw ArgumentError('backupDir and appDir must not be identical');
    }

    final safeLogPath = logPath != null
        ? _sanitizeBatchPath(logPath, 'logPath')
        : r'%TEMP%\vocabflip_update.log';

    return '''@echo off
setlocal
title VocabFlip Update
set "SOURCE_DIR=$safeSource"
set "APP_DIR=$safeAppDir"
set "EXE_PATH=$safeExePath"
set "EXE_NAME=$exeName"
set "EXTRACTED_DIR=$safeExtracted"
set "BACKUP_DIR=$safeBackup"
set "LOG_FILE=$safeLogPath"

echo [%DATE% %TIME%] Starting VocabFlip update >> "%LOG_FILE%"
echo Updating VocabFlip...
echo.
echo Please wait while the update is being installed...
echo.

REM Validate staging source and destination directories
if not exist "%SOURCE_DIR%" (
    echo [%DATE% %TIME%] ERROR: Staging source directory not found: %SOURCE_DIR% >> "%LOG_FILE%"
    goto :relaunch_old
)
if not exist "%APP_DIR%" (
    echo [%DATE% %TIME%] ERROR: Application directory not found: %APP_DIR% >> "%LOG_FILE%"
    goto :relaunch_old
)

REM Wait for app to close (max 30 seconds)
set count=0
:waitloop
tasklist /FI "IMAGENAME eq %EXE_NAME%" 2>NUL | find /I "%EXE_NAME%" >NUL
if "%ERRORLEVEL%"=="0" (
    set /a count+=1
    if %count% GEQ 30 (
        echo [%DATE% %TIME%] ERROR: Timeout waiting for %EXE_NAME% to close >> "%LOG_FILE%"
        goto :cleanup
    )
    timeout /t 1 /nobreak >NUL
    goto :waitloop
)

REM Wait additional 2 seconds for file handles to release
timeout /t 2 /nobreak >NUL

REM Step 1: Create timestamped sibling backup of existing installation
echo Backing up current installation...
mkdir "%BACKUP_DIR%" >NUL 2>&1
if %ERRORLEVEL% NEQ 0 (
    echo [%DATE% %TIME%] ERROR: Failed to create backup directory %BACKUP_DIR% >> "%LOG_FILE%"
    goto :relaunch_old
)
xcopy /E /Y /I /H "%APP_DIR%\\*" "%BACKUP_DIR%\\" >NUL 2>&1
if %ERRORLEVEL% NEQ 0 (
    echo [%DATE% %TIME%] ERROR: Failed to backup existing installation (exit %ERRORLEVEL%) >> "%LOG_FILE%"
    rmdir /S /Q "%BACKUP_DIR%" >NUL 2>&1
    goto :relaunch_old
)

REM Step 2: Copy staged new files into application directory
echo Copying new files...
xcopy /E /Y /I /H "%SOURCE_DIR%\\*" "%APP_DIR%\\" >NUL 2>&1
if %ERRORLEVEL% NEQ 0 (
    echo [%DATE% %TIME%] ERROR: Update copy failed (exit %ERRORLEVEL%). Restoring backup... >> "%LOG_FILE%"
    goto :rollback
)

echo [%DATE% %TIME%] Update installed successfully >> "%LOG_FILE%"
echo Update complete!
echo.
echo Starting VocabFlip...
timeout /t 1 /nobreak >NUL

REM Remove backup folder after successful install
rmdir /S /Q "%BACKUP_DIR%" >NUL 2>&1

REM Start the updated app
start "" "%EXE_PATH%"
goto :cleanup

:rollback
echo Update failed! Restoring previous installation from backup...
xcopy /E /Y /I /H "%BACKUP_DIR%\\*" "%APP_DIR%\\" >NUL 2>&1
if %ERRORLEVEL% NEQ 0 (
    echo [%DATE% %TIME%] CRITICAL: Rollback restore failed (exit %ERRORLEVEL%). Backup kept at %BACKUP_DIR% >> "%LOG_FILE%"
) else (
    echo [%DATE% %TIME%] Rollback restored successfully from %BACKUP_DIR% >> "%LOG_FILE%"
    rmdir /S /Q "%BACKUP_DIR%" >NUL 2>&1
)

:relaunch_old
echo Relaunching previous VocabFlip executable...
timeout /t 1 /nobreak >NUL
if exist "%EXE_PATH%" (
    start "" "%EXE_PATH%"
)

:cleanup
REM Clean up extracted staging files
timeout /t 2 /nobreak >NUL
rmdir /S /Q "%EXTRACTED_DIR%" >NUL 2>&1

REM Delete this batch file
(goto) 2>nul & del "%~f0"
''';
  }

  /// Create and run update batch script (Windows).
  /// Verifies write permission before spawning the updater.
  Future<bool> installAndRestart(String extractedPath) async {
    if (!isSupported) {
      debugPrint('UpdateInstallService: Not Windows, skipping install');
      return false;
    }

    try {
      final appDir = appDirectory;
      if (!await canWriteToAppDirectory(appDir)) {
        debugPrint(
          'UpdateInstallService: Aborting install because app directory is not writable: $appDir',
        );
        return false;
      }

      final exePath = Platform.resolvedExecutable;
      final sourceDir = await resolveStagingRoot(extractedPath);

      final batchPath = path.join(path.dirname(extractedPath), 'update.bat');
      final batchContent = buildInstallBatchScript(
        sourceDir: sourceDir,
        appDir: appDir,
        exePath: exePath,
        extractedPath: extractedPath,
      );

      final batchFile = File(batchPath);
      await batchFile.writeAsString(batchContent);

      debugPrint('UpdateInstallService: Created batch script at $batchPath');

      // Run the batch script in a new window
      await Process.start(
        'cmd',
        ['/c', 'start', '', batchPath],
        mode: ProcessStartMode.detached,
        workingDirectory: path.dirname(batchPath),
      );

      debugPrint('UpdateInstallService: Started update script');
      return true;
    } catch (e) {
      debugPrint('UpdateInstallService: Install error: $e');
      return false;
    }
  }

  /// Verify the extracted update staging root contains both the main
  /// VocabFlip executable and required Flutter Windows runtime files.
  Future<bool> verifyUpdate(String extractedPath) async {
    if (!isSupported) return false;

    try {
      final dir = Directory(extractedPath);
      if (!await dir.exists()) {
        return false;
      }

      final stagingRootPath = await resolveStagingRoot(extractedPath);
      final stagingRoot = Directory(stagingRootPath);
      if (!await stagingRoot.exists()) {
        return false;
      }

      final rootFiles = await stagingRoot
          .list(recursive: false)
          .where((entity) => entity is File)
          .cast<File>()
          .toList();

      final hasExe = rootFiles.any((file) {
        final name = path.basename(file.path).toLowerCase();
        return name.endsWith('.exe') && name.contains('vocabflip');
      });

      if (!hasExe) {
        debugPrint(
          'UpdateInstallService: No VocabFlip executable found in staging root',
        );
        return false;
      }

      final hasFlutterRuntime = rootFiles.any(
        (file) => path.basename(file.path).toLowerCase() == 'flutter_windows.dll',
      );

      if (!hasFlutterRuntime) {
        debugPrint(
          'UpdateInstallService: Missing required flutter_windows.dll in staging root',
        );
        return false;
      }

      return true;
    } catch (e) {
      debugPrint('UpdateInstallService: Verify error: $e');
      return false;
    }
  }

  /// Clean up extracted files.
  Future<void> cleanup(String extractedPath) async {
    if (!isSupported) return;

    try {
      final dir = Directory(extractedPath);
      if (await dir.exists()) {
        await dir.delete(recursive: true);
      }
    } catch (e) {
      debugPrint('UpdateInstallService: Cleanup error: $e');
    }
  }
}
