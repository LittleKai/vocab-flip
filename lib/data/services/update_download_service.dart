import 'dart:io';
import 'package:flutter/foundation.dart';
import 'package:http/http.dart' as http;
import 'package:path_provider/path_provider.dart';
import 'package:path/path.dart' as path;

/// Trusted HTTPS hosts allowed for VocabFlip update downloads and redirects.
const Set<String> kTrustedUpdateHosts = {
  'cdn.giaiphapsangtao.com',
  'github.com',
  'objects.githubusercontent.com',
  'release-assets.githubusercontent.com',
};

/// Returns true only if [uri] uses HTTPS on the standard port, contains no
/// userinfo, and targets an explicitly allowlisted VocabFlip update host.
bool isTrustedUpdateUri(Uri uri) {
  if (uri.scheme.toLowerCase() != 'https') return false;
  if (!uri.hasAuthority || uri.host.isEmpty) return false;
  if (uri.userInfo.isNotEmpty) return false;
  if (uri.hasPort && uri.port != 443) return false;
  return kTrustedUpdateHosts.contains(uri.host.toLowerCase());
}

/// Convenience helper for validating a raw update URL string.
bool isTrustedUpdateUrl(String rawUrl) {
  final trimmed = rawUrl.trim();
  if (trimmed.isEmpty) return false;
  final uri = Uri.tryParse(trimmed);
  if (uri == null) return false;
  return isTrustedUpdateUri(uri);
}

/// Download progress information
class DownloadProgress {
  final int downloadedBytes;
  final int totalBytes;
  final double bytesPerSecond;

  DownloadProgress({
    required this.downloadedBytes,
    required this.totalBytes,
    this.bytesPerSecond = 0,
  });

  double get percentage =>
      totalBytes > 0 ? (downloadedBytes / totalBytes) * 100 : 0;

  String get downloadedFormatted => _formatBytes(downloadedBytes);
  String get totalFormatted => _formatBytes(totalBytes);
  String get speedFormatted => '${_formatBytes(bytesPerSecond.round())}/s';

  static String _formatBytes(int bytes) {
    if (bytes < 1024) return '$bytes B';
    if (bytes < 1024 * 1024) return '${(bytes / 1024).toStringAsFixed(1)} KB';
    return '${(bytes / (1024 * 1024)).toStringAsFixed(1)} MB';
  }
}

/// Service to download update files with progress tracking and strict
/// HTTPS + host allowlist enforcement across redirects.
class UpdateDownloadService {
  static const int maxRedirects = 5;
  static const Set<int> _redirectStatusCodes = {301, 302, 303, 307, 308};

  final http.Client? _client;
  final Future<Directory> Function()? _tempDirProvider;

  UpdateDownloadService({
    http.Client? client,
    Future<Directory> Function()? tempDirProvider,
  })  : _client = client,
        _tempDirProvider = tempDirProvider;

  http.Client get client => _client ?? http.Client();

  /// Download a file from URL to temp directory with progress callback.
  /// Validates the initial URL and every redirect target against
  /// [isTrustedUpdateUri]. Returns the path to the downloaded file, or null.
  Future<String?> downloadUpdate(
    String url, {
    required void Function(DownloadProgress progress) onProgress,
    void Function(String error)? onError,
  }) async {
    final ownedClient = _client == null ? http.Client() : null;
    final activeClient = _client ?? ownedClient!;

    try {
      final initialUri = Uri.tryParse(url.trim());
      if (initialUri == null || !isTrustedUpdateUri(initialUri)) {
        final error = 'Untrusted update URL: $url';
        debugPrint('UpdateDownloadService: $error');
        onError?.call(error);
        return null;
      }

      // Manually follow redirects (max 5 hops) so every hop is allowlist-checked.
      Uri currentUri = initialUri;
      http.StreamedResponse? finalResponse;

      for (int hop = 0; hop <= maxRedirects; hop++) {
        final request = http.Request('GET', currentUri)
          ..followRedirects = false
          ..maxRedirects = 0;
        request.headers['User-Agent'] = 'VocabFlip-App';

        final response = await activeClient.send(request);

        if (_redirectStatusCodes.contains(response.statusCode)) {
          await response.stream.drain<void>();

          if (hop >= maxRedirects) {
            const error = 'Too many redirects while downloading update';
            debugPrint('UpdateDownloadService: $error');
            onError?.call(error);
            return null;
          }

          final location = response.headers['location']?.trim();
          if (location == null || location.isEmpty) {
            const error = 'Redirect response missing Location header';
            debugPrint('UpdateDownloadService: $error');
            onError?.call(error);
            return null;
          }

          final nextUri = currentUri.resolve(location);
          if (!isTrustedUpdateUri(nextUri)) {
            final error = 'Untrusted redirect target: $nextUri';
            debugPrint('UpdateDownloadService: $error');
            onError?.call(error);
            return null;
          }

          currentUri = nextUri;
          continue;
        }

        finalResponse = response;
        break;
      }

      if (finalResponse == null) {
        const error = 'Download failed: no final response';
        debugPrint('UpdateDownloadService: $error');
        onError?.call(error);
        return null;
      }

      if (finalResponse.statusCode != 200) {
        await finalResponse.stream.drain<void>();
        final error = 'Download failed: HTTP ${finalResponse.statusCode}';
        debugPrint('UpdateDownloadService: $error');
        onError?.call(error);
        return null;
      }

      // Get temp directory and sanitize file name from the initial URL.
      final tempDir = await (_tempDirProvider ?? getTemporaryDirectory)();
      final rawFileName = path.basename(initialUri.path);
      final fileName =
          (rawFileName.isEmpty || rawFileName == '.' || rawFileName == '..')
              ? 'vocabflip_update.zip'
              : rawFileName;
      final filePath = path.join(tempDir.path, 'vocabflip_update', fileName);

      // Create directory if needed
      final dir = Directory(path.dirname(filePath));
      if (!await dir.exists()) {
        await dir.create(recursive: true);
      }

      final totalBytes = finalResponse.contentLength ?? 0;
      int downloadedBytes = 0;
      DateTime lastSpeedUpdate = DateTime.now();
      int lastBytes = 0;
      double bytesPerSecond = 0;

      // Create output file
      final file = File(filePath);
      final sink = file.openWrite();

      try {
        await for (final chunk in finalResponse.stream) {
          sink.add(chunk);
          downloadedBytes += chunk.length;

          // Calculate speed every 500ms
          final now = DateTime.now();
          final elapsed = now.difference(lastSpeedUpdate).inMilliseconds;
          if (elapsed >= 500) {
            bytesPerSecond =
                (downloadedBytes - lastBytes) / (elapsed / 1000);
            lastSpeedUpdate = now;
            lastBytes = downloadedBytes;
          }

          onProgress(DownloadProgress(
            downloadedBytes: downloadedBytes,
            totalBytes: totalBytes,
            bytesPerSecond: bytesPerSecond,
          ));
        }

        await sink.flush();
        await sink.close();

        debugPrint('UpdateDownloadService: Downloaded to $filePath');
        return filePath;
      } catch (e) {
        await sink.close();
        // Clean up partial file
        if (await file.exists()) {
          await file.delete();
        }
        rethrow;
      }
    } catch (e) {
      final error = 'Download error: $e';
      debugPrint('UpdateDownloadService: $error');
      onError?.call(error);
      return null;
    } finally {
      ownedClient?.close();
    }
  }

  /// Clean up old update files
  Future<void> cleanupOldUpdates() async {
    try {
      final tempDir = await (_tempDirProvider ?? getTemporaryDirectory)();
      final updateDir = Directory(path.join(tempDir.path, 'vocabflip_update'));

      if (await updateDir.exists()) {
        await updateDir.delete(recursive: true);
        debugPrint('UpdateDownloadService: Cleaned up old updates');
      }
    } catch (e) {
      debugPrint('UpdateDownloadService: Cleanup error: $e');
    }
  }

  void dispose() {
    if (_client != null) {
      _client.close();
    }
  }
}
