import 'dart:async';
import 'dart:io';
import 'package:flutter_test/flutter_test.dart';
import 'package:http/http.dart' as http;
import 'package:vocabflip/data/models/app_version.dart';
import 'package:vocabflip/data/services/update_download_service.dart';

class _ScriptedHttpClient extends http.BaseClient {
  final Future<http.StreamedResponse> Function(http.BaseRequest request)
      _handler;
  final List<Uri> requestedUris = [];

  _ScriptedHttpClient(this._handler);

  @override
  Future<http.StreamedResponse> send(http.BaseRequest request) {
    requestedUris.add(request.url);
    return _handler(request);
  }
}

void main() {
  group('isTrustedUpdateUri & isTrustedUpdateUrl', () {
    test('accepts explicitly allowlisted HTTPS hosts', () {
      const validUrls = [
        'https://cdn.giaiphapsangtao.com/file/alpha-studio/vocabflip-app/releases/vocabflip-windows-v1.2.8.zip',
        'https://github.com/LittleKai/vocab-flip/releases/download/v1.2.8/vocabflip-windows-v1.2.8.zip',
        'https://objects.githubusercontent.com/github-production-release-asset-123/update.zip',
        'https://release-assets.githubusercontent.com/github-production-release-asset-123/update.zip',
        'HTTPS://CDN.GIAIPHAPSANGTAO.COM:443/file/alpha-studio/update.zip',
      ];

      for (final raw in validUrls) {
        expect(isTrustedUpdateUrl(raw), isTrue, reason: 'Should accept $raw');
        expect(isTrustedUpdateUri(Uri.parse(raw)), isTrue);
      }
    });

    test('rejects http://, lookalike/evil hosts, userinfo, non-443 ports, and non-https', () {
      const invalidUrls = [
        'http://cdn.giaiphapsangtao.com/file/alpha-studio/update.zip',
        'http://github.com/LittleKai/vocab-flip/releases/download/v1.2.8/update.zip',
        'https://github.com.evil.com/update.zip',
        'https://cdn.giaiphapsangtao.com.evil.com/update.zip',
        'https://evilgithub.com/update.zip',
        'https://sub.github.com/update.zip',
        'https://evil.example/update.zip',
        'https://github.com@evil.com/update.zip',
        'https://cdn.giaiphapsangtao.com:8443/update.zip',
        'file:///C:/Windows/System32/cmd.exe',
        'ftp://cdn.giaiphapsangtao.com/update.zip',
        '',
        'not a valid url',
      ];

      for (final raw in invalidUrls) {
        expect(isTrustedUpdateUrl(raw), isFalse, reason: 'Should reject $raw');
      }
    });
  });

  group('AppVersion.fromJson security and SHA-256 parsing', () {
    const validWinSha =
        'a1b2c3d4e5f60718293a4b5c6d7e8f90a1b2c3d4e5f60718293a4b5c6d7e8f90';
    const validApkSha =
        '0123456789ABCDEF0123456789ABCDEF0123456789ABCDEF0123456789ABCDEF';

    test('parses trusted URLs and per-asset sha256 digests', () {
      final version = AppVersion.fromJson({
        'tag_name': 'v1.2.8',
        'body': '## English\n- Hardened updater',
        'published_at': '2026-11-22T00:00:00Z',
        'assets': [
          {
            'name': 'vocabflip-windows-v1.2.8.zip',
            'browser_download_url':
                'https://cdn.giaiphapsangtao.com/file/alpha-studio/vocabflip-app/releases/vocabflip-windows-v1.2.8.zip',
            'sha256': validWinSha,
          },
          {
            'name': 'vocabflip-v1.2.8.apk',
            'browser_download_url':
                'https://cdn.giaiphapsangtao.com/file/alpha-studio/vocabflip-app/releases/vocabflip-v1.2.8.apk',
            'sha256': validApkSha,
          },
        ],
      });

      expect(version.downloadUrl,
          contains('https://cdn.giaiphapsangtao.com/'));
      expect(version.apkDownloadUrl,
          contains('https://cdn.giaiphapsangtao.com/'));
      expect(version.sha256, validWinSha);
      expect(version.apkSha256, validApkSha.toLowerCase());
    });

    test('supports top-level windows_sha256/android_sha256 and legacy v1.2.7 manifests', () {
      final withTopLevel = AppVersion.fromJson({
        'tag_name': 'v1.2.8',
        'windows_sha256': validWinSha.toUpperCase(),
        'android_sha256': validApkSha,
        'assets': [
          {
            'name': 'vocabflip-windows-v1.2.8.zip',
            'browser_download_url':
                'https://github.com/LittleKai/vocab-flip/releases/download/v1.2.8/vocabflip-windows-v1.2.8.zip',
          },
        ],
      });
      expect(withTopLevel.sha256, validWinSha);
      expect(withTopLevel.apkSha256, validApkSha.toLowerCase());

      final legacyV127 = AppVersion.fromJson({
        'tag_name': 'v1.2.7',
        'assets': [
          {
            'name': 'vocabflip-windows-v1.2.7.zip',
            'browser_download_url':
                'https://cdn.giaiphapsangtao.com/file/alpha-studio/vocabflip-app/releases/vocabflip-windows-v1.2.7.zip',
          },
        ],
      });
      expect(legacyV127.downloadUrl, isNotEmpty);
      expect(legacyV127.sha256, isNull);
    });

    test('ignores untrusted browser_download_url schemes and hosts', () {
      final version = AppVersion.fromJson({
        'tag_name': 'v1.2.8',
        'assets': [
          {
            'name': 'vocabflip-windows-v1.2.8.zip',
            'browser_download_url': 'http://cdn.giaiphapsangtao.com/evil.zip',
          },
          {
            'name': 'vocabflip-v1.2.8.apk',
            'browser_download_url': 'https://github.com.evil.com/evil.apk',
          },
        ],
      });

      expect(version.downloadUrl, isEmpty);
      expect(version.apkDownloadUrl, isEmpty);
    });

    test('throws FormatException on invalid or conflicting sha256 digest', () {
      expect(
        () => AppVersion.fromJson({
          'tag_name': 'v1.2.8',
          'assets': [
            {
              'name': 'vocabflip-windows-v1.2.8.zip',
              'browser_download_url':
                  'https://cdn.giaiphapsangtao.com/vocabflip-windows-v1.2.8.zip',
              'sha256': 'not-a-valid-hex-digest',
            },
          ],
        }),
        throwsFormatException,
      );

      expect(
        () => AppVersion.fromJson({
          'tag_name': 'v1.2.8',
          'windows_sha256': '0' * 64,
          'assets': [
            {
              'name': 'vocabflip-windows-v1.2.8.zip',
              'browser_download_url':
                  'https://cdn.giaiphapsangtao.com/vocabflip-windows-v1.2.8.zip',
              'sha256': validWinSha,
            },
          ],
        }),
        throwsFormatException,
      );
    });
  });

  group('UpdateDownloadService redirect & allowlist enforcement', () {
    late Directory tempDir;

    setUp(() async {
      tempDir = await Directory.systemTemp.createTemp('vocabflip_dl_test_');
    });

    tearDown(() async {
      if (await tempDir.exists()) {
        await tempDir.delete(recursive: true);
      }
    });

    test('blocks untrusted initial URL before making any network request',
        () async {
      final client = _ScriptedHttpClient((req) async {
        fail('Network request should never be sent for untrusted URL');
      });
      final service = UpdateDownloadService(
        client: client,
        tempDirProvider: () async => tempDir,
      );

      String? errorMessage;
      final result = await service.downloadUpdate(
        'http://cdn.giaiphapsangtao.com/vocabflip-windows-v1.2.8.zip',
        onProgress: (_) {},
        onError: (e) => errorMessage = e,
      );

      expect(result, isNull);
      expect(errorMessage, contains('Untrusted update URL'));
      expect(client.requestedUris, isEmpty);
    });

    test('follows trusted HTTPS redirect chain and writes downloaded bytes',
        () async {
      final payload = 'mock-zip-content'.codeUnits;
      final client = _ScriptedHttpClient((req) async {
        expect(req.followRedirects, isFalse);
        if (req.url.host == 'github.com') {
          return http.StreamedResponse(
            const Stream.empty(),
            302,
            headers: {
              'location':
                  'https://objects.githubusercontent.com/releases/vocabflip-windows-v1.2.8.zip',
            },
          );
        }
        return http.StreamedResponse(
          Stream.value(payload),
          200,
          contentLength: payload.length,
        );
      });

      final service = UpdateDownloadService(
        client: client,
        tempDirProvider: () async => tempDir,
      );

      DownloadProgress? lastProgress;
      final filePath = await service.downloadUpdate(
        'https://github.com/LittleKai/vocab-flip/releases/download/v1.2.8/vocabflip-windows-v1.2.8.zip',
        onProgress: (p) => lastProgress = p,
      );

      expect(filePath, isNotNull);
      expect(await File(filePath!).readAsBytes(), payload);
      expect(lastProgress?.downloadedBytes, payload.length);
      expect(client.requestedUris.length, 2);
      expect(client.requestedUris.last.host, 'objects.githubusercontent.com');
    });

    test('fails closed on redirect to untrusted host or plain HTTP downgrade',
        () async {
      for (final maliciousTarget in [
        'https://github.com.evil.com/payload.zip',
        'http://objects.githubusercontent.com/downgraded.zip',
      ]) {
        final client = _ScriptedHttpClient((req) async {
          if (req.url.host == 'github.com') {
            return http.StreamedResponse(
              const Stream.empty(),
              302,
              headers: {'location': maliciousTarget},
            );
          }
          fail('Should never follow redirect to $maliciousTarget');
        });

        final service = UpdateDownloadService(
          client: client,
          tempDirProvider: () async => tempDir,
        );

        String? errorMessage;
        final result = await service.downloadUpdate(
          'https://github.com/LittleKai/vocab-flip/releases/download/v1.2.8/vocabflip-windows-v1.2.8.zip',
          onProgress: (_) {},
          onError: (e) => errorMessage = e,
        );

        expect(result, isNull);
        expect(errorMessage, contains('Untrusted redirect target'));
        expect(client.requestedUris.length, 1);
      }
    });

    test('fails closed when redirect chain exceeds maxRedirects (5 hops)',
        () async {
      int hop = 0;
      final client = _ScriptedHttpClient((req) async {
        hop++;
        return http.StreamedResponse(
          const Stream.empty(),
          302,
          headers: {
            'location':
                'https://cdn.giaiphapsangtao.com/hop-$hop/vocabflip-windows-v1.2.8.zip',
          },
        );
      });

      final service = UpdateDownloadService(
        client: client,
        tempDirProvider: () async => tempDir,
      );

      String? errorMessage;
      final result = await service.downloadUpdate(
        'https://cdn.giaiphapsangtao.com/start/vocabflip-windows-v1.2.8.zip',
        onProgress: (_) {},
        onError: (e) => errorMessage = e,
      );

      expect(result, isNull);
      expect(errorMessage, contains('Too many redirects'));
      expect(client.requestedUris.length, UpdateDownloadService.maxRedirects + 1);
    });
  });
}
