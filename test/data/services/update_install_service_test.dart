import 'dart:io';
import 'package:archive/archive.dart';
import 'package:crypto/crypto.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:package_info_plus/package_info_plus.dart';
import 'package:path/path.dart' as path;
import 'package:shared_preferences/shared_preferences.dart';
import 'package:vocabflip/data/local/preferences/app_preferences.dart';
import 'package:vocabflip/data/models/app_version.dart';
import 'package:vocabflip/data/repositories/update_repository.dart';
import 'package:vocabflip/data/services/update_download_service.dart';
import 'package:vocabflip/data/services/update_install_service.dart';
import 'package:vocabflip/presentation/providers/update_provider.dart';

Future<File> _writeZip(Directory dir, String name, Map<String, String> entries) async {
  final archive = Archive();
  entries.forEach((entryName, content) {
    final bytes = content.codeUnits;
    archive.addFile(ArchiveFile(entryName, bytes.length, bytes));
  });
  final encoded = ZipEncoder().encode(archive)!;
  final file = File(path.join(dir.path, name));
  await file.create(recursive: true);
  await file.writeAsBytes(encoded, flush: true);
  return file;
}

class _UnwritableInstallService extends UpdateInstallService {
  bool installCalled = false;

  @override
  Future<bool> canWriteToAppDirectory([String? targetAppDir]) async => false;

  @override
  Future<String?> extractUpdate(
    String zipPath, {
    String? expectedSha256,
    bool requireDigest = true,
  }) async {
    return path.dirname(zipPath);
  }

  @override
  Future<bool> verifyUpdate(String extractedPath) async => true;

  @override
  Future<bool> installAndRestart(String extractedPath) async {
    installCalled = true;
    return true;
  }
}

class _StubDownloadService extends UpdateDownloadService {
  final String fakeZipPath;
  _StubDownloadService(this.fakeZipPath);

  @override
  Future<String?> downloadUpdate(
    String url, {
    required void Function(DownloadProgress progress) onProgress,
    void Function(String error)? onError,
  }) async {
    return fakeZipPath;
  }
}

class _StubUpdateRepository extends UpdateRepository {
  final AppVersion? _fakeRelease;

  _StubUpdateRepository({
    required super.preferences,
    required super.installService,
    required super.downloadService,
    AppVersion? fakeRelease,
  })  : _fakeRelease = fakeRelease,
        super(metadataUrl: 'https://cdn.giaiphapsangtao.com/version.json');

  @override
  Future<AppVersion?> checkForUpdates({bool isAutoCheck = false}) async {
    return _fakeRelease;
  }
}

void main() {
  TestWidgetsFlutterBinding.ensureInitialized();

  group('UpdateInstallService.resolveSafeArchiveEntryPath (Zip-Slip)', () {
    test('accepts normal nested entries and rejects traversal/absolute paths', () {
      const root = r'C:\Temp\vocabflip_extract';

      expect(
        UpdateInstallService.resolveSafeArchiveEntryPath(root, 'vocabflip.exe'),
        isNotNull,
      );
      expect(
        UpdateInstallService.resolveSafeArchiveEntryPath(
          root,
          'data/flutter_assets/AssetManifest.json',
        ),
        isNotNull,
      );

      const maliciousEntries = [
        '../evil.exe',
        r'..\evil.exe',
        'sub/../../evil.exe',
        r'sub\..\..\evil.exe',
        r'C:\Windows\evil.exe',
        'C:/Windows/evil.exe',
        'C:evil.exe',
        '/etc/passwd',
        r'\\server\share\evil.exe',
        'foo\x00bar.exe',
        '',
        '.',
        '..',
      ];

      for (final entry in maliciousEntries) {
        expect(
          UpdateInstallService.resolveSafeArchiveEntryPath(root, entry),
          isNull,
          reason: 'Should reject malicious entry "$entry"',
        );
      }
    });
  });

  group('UpdateInstallService pre-extraction SHA-256, Zip-Slip & verifyUpdate', () {
    late Directory tempDir;
    late UpdateInstallService service;

    setUp(() async {
      tempDir = await Directory.systemTemp.createTemp('vocabflip_install_test_');
      service = UpdateInstallService();
    });

    tearDown(() async {
      if (await tempDir.exists()) {
        await tempDir.delete(recursive: true);
      }
    });

    test('rejects ZIP on SHA-256 mismatch BEFORE creating extraction directory',
        () async {
      if (!Platform.isWindows) return;

      final subDir = Directory(path.join(tempDir.path, 'dl'));
      final zipFile = await _writeZip(subDir, 'update.zip', {
        'vocabflip.exe': 'exe-data',
        'flutter_windows.dll': 'dll-data',
      });

      final extracted = await service.extractUpdate(
        zipFile.path,
        expectedSha256: '0' * 64,
      );

      expect(extracted, isNull);
      final siblings = await subDir.list().toList();
      expect(siblings.length, 1,
          reason: 'No extracted_* staging folder should be created on mismatch');
    });

    test('accepts ZIP when SHA-256 matches (case-insensitive) and verifies runtime files',
        () async {
      if (!Platform.isWindows) return;

      final subDir = Directory(path.join(tempDir.path, 'dl_ok'));
      final zipFile = await _writeZip(subDir, 'update.zip', {
        'vocabflip.exe': 'exe-data',
        'flutter_windows.dll': 'dll-data',
      });
      final digest = sha256.convert(await zipFile.readAsBytes()).toString();

      final extracted = await service.extractUpdate(
        zipFile.path,
        expectedSha256: digest.toUpperCase(),
        requireDigest: true,
      );

      expect(extracted, isNotNull);
      expect(await service.verifyUpdate(extracted!), isTrue);
    });

    test('fails closed by default when manifest omits sha256',
        () async {
      if (!Platform.isWindows) return;

      final subDir = Directory(path.join(tempDir.path, 'dl_nodigest'));
      final zipFile = await _writeZip(subDir, 'update.zip', {
        'vocabflip.exe': 'exe-data',
        'flutter_windows.dll': 'dll-data',
      });

      final defaultResult = await service.extractUpdate(zipFile.path);
      expect(defaultResult, isNull);

      final strictResult = await service.extractUpdate(
        zipFile.path,
        requireDigest: true,
      );
      expect(strictResult, isNull);

      final legacyResult = await service.extractUpdate(
        zipFile.path,
        requireDigest: false,
      );
      expect(legacyResult, isNotNull);
    });

    test('extractUpdate rejects Zip-Slip ../evil.exe and cleans up staging',
        () async {
      if (!Platform.isWindows) return;

      final subDir = Directory(path.join(tempDir.path, 'dl_slip'));
      final zipFile = await _writeZip(subDir, 'evil.zip', {
        'vocabflip.exe': 'ok',
        '../evil.exe': 'pwned',
      });
      final digest = sha256.convert(await zipFile.readAsBytes()).toString();

      final extracted = await service.extractUpdate(
        zipFile.path,
        expectedSha256: digest,
      );

      expect(extracted, isNull);
      expect(await File(path.join(subDir.path, 'evil.exe')).exists(), isFalse);
      expect(await File(path.join(tempDir.path, 'evil.exe')).exists(), isFalse);
      final remainingDirs =
          (await subDir.list().toList()).whereType<Directory>().toList();
      expect(remainingDirs, isEmpty);
    });

    test('verifyUpdate requires both vocabflip exe and flutter_windows.dll in staging root',
        () async {
      if (!Platform.isWindows) return;

      final exeOnlyDir = Directory(path.join(tempDir.path, 'exe_only'));
      await exeOnlyDir.create(recursive: true);
      await File(path.join(exeOnlyDir.path, 'vocabflip.exe')).writeAsString('x');
      expect(await service.verifyUpdate(exeOnlyDir.path), isFalse);

      final dllOnlyDir = Directory(path.join(tempDir.path, 'dll_only'));
      await dllOnlyDir.create(recursive: true);
      await File(path.join(dllOnlyDir.path, 'flutter_windows.dll'))
          .writeAsString('x');
      expect(await service.verifyUpdate(dllOnlyDir.path), isFalse);

      // Nested single folder containing both required files should pass
      final nestedOuter = Directory(path.join(tempDir.path, 'nested_valid'));
      final nestedInner = Directory(path.join(nestedOuter.path, 'Release'));
      await nestedInner.create(recursive: true);
      await File(path.join(nestedInner.path, 'vocabflip.exe')).writeAsString('x');
      await File(path.join(nestedInner.path, 'flutter_windows.dll'))
          .writeAsString('x');
      expect(await service.verifyUpdate(nestedOuter.path), isTrue);
    });
  });

  group('Pre-exit write check (canWriteToAppDirectory & UpdateProvider)', () {
    late Directory tempDir;

    setUp(() async {
      tempDir = await Directory.systemTemp.createTemp('vocabflip_write_test_');
    });

    tearDown(() async {
      if (await tempDir.exists()) {
        await tempDir.delete(recursive: true);
      }
    });

    test('canWriteToAppDirectory succeeds for writable dir and cleans up probe file',
        () async {
      final service = UpdateInstallService();
      expect(await service.canWriteToAppDirectory(tempDir.path), isTrue);
      final leftover = await tempDir.list().toList();
      expect(leftover, isEmpty);
    });

    test('canWriteToAppDirectory returns false for missing, empty, file, or read-only ACL dir',
        () async {
      final service = UpdateInstallService();
      expect(await service.canWriteToAppDirectory(''), isFalse);
      expect(
        await service.canWriteToAppDirectory(
            path.join(tempDir.path, 'non_existent')),
        isFalse,
      );

      final regularFile = File(path.join(tempDir.path, 'not_a_dir.txt'));
      await regularFile.writeAsString('hello');
      expect(await service.canWriteToAppDirectory(regularFile.path), isFalse);

      if (Platform.isWindows) {
        final lockedDir = Directory(path.join(tempDir.path, 'locked_app_dir'));
        await lockedDir.create(recursive: true);
        final username = Platform.environment['USERNAME'];
        if (username != null && username.isNotEmpty) {
          final deny = await Process.run(
            'icacls',
            [lockedDir.path, '/deny', '$username:(OI)(CI)(W)'],
          );
          addTearDown(() async {
            await Process.run(
              'icacls',
              [lockedDir.path, '/remove:d', username],
            );
          });
          if (deny.exitCode == 0) {
            expect(await service.canWriteToAppDirectory(lockedDir.path), isFalse);
          }
        }
      }
    });

    test('UpdateProvider.installAndRestart aborts cleanly without calling exit(0) when appDir is unwritable',
        () async {
      SharedPreferences.setMockInitialValues({});
      PackageInfo.setMockInitialValues(
        appName: 'VocabFlip',
        packageName: 'com.vocabflip.app',
        version: '1.2.7',
        buildNumber: '23',
        buildSignature: '',
      );
      final prefs = AppPreferences();
      await prefs.init();
      final installService = _UnwritableInstallService();
      final dummyZip = File(path.join(tempDir.path, 'update.zip'));
      await dummyZip.writeAsString('zip');

      int? exitCodeCalled;
      final fakeRelease = AppVersion(
        version: 'v9.9.9',
        buildNumber: 999,
        downloadUrl:
            'https://cdn.giaiphapsangtao.com/file/alpha-studio/vocabflip-app/releases/vocabflip-windows-v9.9.9.zip',
        releaseNotes: const {'en': 'Test'},
        publishedAt: DateTime.utc(2026, 11, 22),
      );
      final repo = _StubUpdateRepository(
        preferences: prefs,
        installService: installService,
        downloadService: _StubDownloadService(dummyZip.path),
        fakeRelease: fakeRelease,
      );

      final provider = UpdateProvider(
        installService: installService,
        repository: repo,
        exitProcess: (code) => exitCodeCalled = code,
      );
      await provider.init(prefs);
      await provider.checkForUpdates();

      final downloaded = await provider.downloadUpdate();
      expect(downloaded, isTrue);

      final installed = await provider.installAndRestart();
      expect(installed, isFalse);
      expect(provider.state, UpdateState.error);
      expect(provider.error, contains('Cannot write to application directory'));
      expect(installService.installCalled, isFalse);
      expect(exitCodeCalled, isNull,
          reason: 'Must never call exit(0) when app directory is unwritable');
    });
  });

  group('UpdateInstallService.buildInstallBatchScript (backup + rollback + relaunch)', () {
    test('generates batch script with sibling backup, rollback on copy error, logging, and old-exe relaunch',
        () {
      final script = UpdateInstallService.buildInstallBatchScript(
        sourceDir: r'C:\Temp\vocabflip_update\extracted_123',
        appDir: r'C:\Users\Alice\VocabFlip',
        exePath: r'C:\Users\Alice\VocabFlip\vocabflip.exe',
        extractedPath: r'C:\Temp\vocabflip_update\extracted_123',
        timestampMs: 1700000000000,
      );

      // Sibling timestamped backup folder
      expect(script, contains(r'set "BACKUP_DIR=C:\Users\Alice\VocabFlip_backup_1700000000000"'));
      expect(script, contains(r'set "LOG_FILE=%TEMP%\vocabflip_update.log"'));

      // Backup step copies live appDir -> backupDir, aborts & relaunches old exe if backup fails
      expect(script, contains(r'mkdir "%BACKUP_DIR%"'));
      expect(script, contains(r'xcopy /E /Y /I /H "%APP_DIR%\*" "%BACKUP_DIR%\"'));
      expect(script, contains('goto :relaunch_old'));

      // Staged install step copies sourceDir -> appDir and jumps to :rollback on failure
      expect(script, contains(r'xcopy /E /Y /I /H "%SOURCE_DIR%\*" "%APP_DIR%\"'));
      expect(script, contains('goto :rollback'));

      // Rollback restores backupDir -> appDir, logs to %TEMP%\vocabflip_update.log, and relaunches original exe
      expect(script, contains(':rollback'));
      expect(script, contains(r'xcopy /E /Y /I /H "%BACKUP_DIR%\*" "%APP_DIR%\"'));
      expect(script, contains('>> "%LOG_FILE%"'));
      expect(script, contains(':relaunch_old'));
      expect(script, contains(r'start "" "%EXE_PATH%"'));

      // Cleans up backup & extracted staging directory
      expect(script, contains(r'rmdir /S /Q "%BACKUP_DIR%"'));
      expect(script, contains(r'rmdir /S /Q "%EXTRACTED_DIR%"'));
    });

    test('rejects unsafe batch metacharacters and drive-root targets', () {
      expect(
        () => UpdateInstallService.buildInstallBatchScript(
          sourceDir: r'C:\Temp\stage & calc.exe',
          appDir: r'C:\Users\Alice\VocabFlip',
          exePath: r'C:\Users\Alice\VocabFlip\vocabflip.exe',
          extractedPath: r'C:\Temp\stage',
        ),
        throwsArgumentError,
      );

      expect(
        () => UpdateInstallService.buildInstallBatchScript(
          sourceDir: r'C:\Temp\stage',
          appDir: r'C:\',
          exePath: r'C:\vocabflip.exe',
          extractedPath: r'C:\Temp\stage',
        ),
        throwsArgumentError,
      );
    });

    test('quotes paths inside parenthesized if blocks so cmd.exe handles Program Files (x86)',
        () async {
      final tempDir = await Directory.systemTemp.createTemp('vocabflip_bat_test_');
      addTearDown(() async {
        if (await tempDir.exists()) {
          await tempDir.delete(recursive: true);
        }
      });

      final missingSource = path.join(tempDir.path, 'missing_stage');
      final parenAppDir = path.join(tempDir.path, 'Program Files (x86)', 'VocabFlip');
      final logPath = path.join(tempDir.path, 'update.log');
      final script = UpdateInstallService.buildInstallBatchScript(
        sourceDir: missingSource,
        appDir: parenAppDir,
        exePath: path.join(parenAppDir, 'vocabflip_nonexistent.exe'),
        extractedPath: missingSource,
        backupDir: path.join(tempDir.path, 'Program Files (x86)', 'VocabFlip_backup_1'),
        logPath: logPath,
      );

      expect(script, contains('"%SOURCE_DIR%" >> "%LOG_FILE%"'));
      expect(script, contains('"%APP_DIR%" >> "%LOG_FILE%"'));
      expect(script, contains('"%BACKUP_DIR%" >> "%LOG_FILE%"'));

      if (Platform.isWindows) {
        final batFile = File(path.join(tempDir.path, 'test_update.bat'));
        await batFile.writeAsString(script);
        final res = await Process.run('cmd.exe', ['/c', batFile.path]);
        expect(res.exitCode, 0, reason: 'stderr: ${res.stderr}');
        expect('${res.stdout}\n${res.stderr}', isNot(contains('unexpected at this time')));
      }
    });
  });
}
