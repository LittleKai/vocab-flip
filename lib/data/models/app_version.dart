import '../services/update_download_service.dart';

final RegExp _sha256HexPattern = RegExp(r'^[a-fA-F0-9]{64}$');

/// Returns true if [value] is a valid 64-character hexadecimal SHA-256 digest.
bool isValidSha256Hex(String value) => _sha256HexPattern.hasMatch(value.trim());

/// Model representing an app version from release metadata.
class AppVersion {
  final String version;
  final int buildNumber;
  final String downloadUrl;
  final String apkDownloadUrl;
  final String? sha256;
  final String? apkSha256;
  final Map<String, String> releaseNotes;
  final DateTime publishedAt;
  final bool isMandatory;

  AppVersion({
    required this.version,
    required this.buildNumber,
    required this.downloadUrl,
    this.apkDownloadUrl = '',
    this.sha256,
    this.apkSha256,
    required this.releaseNotes,
    required this.publishedAt,
    this.isMandatory = false,
  });

  /// Parse version string to compare (e.g., "1.2.3" -> [1, 2, 3])
  List<int> get versionParts {
    final cleanVersion = version.replaceAll(RegExp(r'^v'), '');
    return cleanVersion.split('.').map((part) {
      final numPart = part.replaceAll(RegExp(r'[^0-9]'), '');
      return int.tryParse(numPart) ?? 0;
    }).toList();
  }

  /// Compare with another version
  /// Returns: 1 if this > other, -1 if this < other, 0 if equal
  int compareTo(AppVersion other) {
    final thisParts = versionParts;
    final otherParts = other.versionParts;

    for (int i = 0; i < 3; i++) {
      final thisVal = i < thisParts.length ? thisParts[i] : 0;
      final otherVal = i < otherParts.length ? otherParts[i] : 0;

      if (thisVal > otherVal) return 1;
      if (thisVal < otherVal) return -1;
    }
    return 0;
  }

  /// Compare with version string
  bool isNewerThan(String otherVersion) {
    final other = AppVersion(
      version: otherVersion,
      buildNumber: 0,
      downloadUrl: '',
      releaseNotes: {},
      publishedAt: DateTime.now(),
    );
    return compareTo(other) > 0;
  }

  /// Get release notes for a specific language, fallback to English
  String getReleaseNotes(String locale) {
    return releaseNotes[locale] ?? releaseNotes['en'] ?? '';
  }

  static String? _parseOptionalSha256(Object? raw, String fieldName) {
    if (raw == null) return null;
    if (raw is! String) {
      throw FormatException('$fieldName must be a 64-char hex string');
    }
    final trimmed = raw.trim();
    if (trimmed.isEmpty) return null;
    if (!isValidSha256Hex(trimmed)) {
      throw FormatException('Invalid SHA-256 hex digest in $fieldName');
    }
    return trimmed.toLowerCase();
  }

  static String? _mergeSha256(
    String? assetDigest,
    String? topLevelDigest,
    String label,
  ) {
    if (assetDigest != null &&
        topLevelDigest != null &&
        assetDigest != topLevelDigest) {
      throw FormatException('Conflicting SHA-256 digests for $label');
    }
    return assetDigest ?? topLevelDigest;
  }

  factory AppVersion.fromJson(Map<String, dynamic> json) {
    final tagName = json['tag_name'] as String? ?? 'v0.0.0';
    final body = json['body'] as String? ?? '';

    // Parse release notes from body
    // Expected format:
    // ## English
    // - Change 1
    // - Change 2
    //
    // ## Vietnamese
    // - Thay doi 1
    // - Thay doi 2
    final releaseNotes = _parseReleaseNotes(body);

    // Check if mandatory update (body contains [MANDATORY])
    final isMandatory = body.contains('[MANDATORY]');

    // Parse optional top-level SHA-256 fields (strict hex validation when present)
    final topLevelWindowsSha256 =
        _parseOptionalSha256(json['windows_sha256'], 'windows_sha256');
    final topLevelAndroidSha256 =
        _parseOptionalSha256(json['android_sha256'], 'android_sha256');

    // Find platform-specific assets (only accepting allowlisted HTTPS URLs)
    String downloadUrl = '';
    String apkDownloadUrl = '';
    String? windowsAssetSha256;
    String? androidAssetSha256;
    final assets = json['assets'] as List<dynamic>? ?? [];

    for (final asset in assets) {
      if (asset is! Map) continue;
      final name = asset['name'] as String? ?? '';
      final url = (asset['browser_download_url'] as String? ?? '').trim();
      final assetSha = _parseOptionalSha256(asset['sha256'], 'assets[].sha256');

      if (!isTrustedUpdateUrl(url)) {
        continue;
      }

      // Windows ZIP
      if (name.toLowerCase().contains('windows') &&
          name.toLowerCase().endsWith('.zip')) {
        downloadUrl = url;
        windowsAssetSha256 = assetSha;
      }
      // Android APK
      if (name.toLowerCase().endsWith('.apk')) {
        apkDownloadUrl = url;
        androidAssetSha256 = assetSha;
      }
    }

    // Fallback: try to find any trusted ZIP for Windows
    if (downloadUrl.isEmpty) {
      for (final asset in assets) {
        if (asset is! Map) continue;
        final name = asset['name'] as String? ?? '';
        final url = (asset['browser_download_url'] as String? ?? '').trim();
        final assetSha =
            _parseOptionalSha256(asset['sha256'], 'assets[].sha256');
        if (name.toLowerCase().endsWith('.zip') && isTrustedUpdateUrl(url)) {
          downloadUrl = url;
          windowsAssetSha256 = assetSha;
          break;
        }
      }
    }

    final resolvedWindowsSha256 = _mergeSha256(
      windowsAssetSha256,
      topLevelWindowsSha256,
      'windows',
    );
    final resolvedAndroidSha256 = _mergeSha256(
      androidAssetSha256,
      topLevelAndroidSha256,
      'android',
    );

    return AppVersion(
      version: tagName,
      buildNumber: _parseBuildNumber(tagName),
      downloadUrl: downloadUrl,
      apkDownloadUrl: apkDownloadUrl,
      sha256: resolvedWindowsSha256,
      apkSha256: resolvedAndroidSha256,
      releaseNotes: releaseNotes,
      publishedAt: DateTime.tryParse(json['published_at'] as String? ?? '') ??
          DateTime.now(),
      isMandatory: isMandatory,
    );
  }

  static int _parseBuildNumber(String tagName) {
    // Extract build number from tag like v1.2.3+45 or v1.2.3-45
    final buildMatch = RegExp(r'[+\-](\d+)').firstMatch(tagName);
    if (buildMatch != null) {
      return int.tryParse(buildMatch.group(1)!) ?? 0;
    }

    // If no build number, calculate from version
    final cleanVersion = tagName.replaceAll(RegExp(r'^v'), '');
    final parts = cleanVersion.split('.').map((p) {
      final num = p.replaceAll(RegExp(r'[^0-9]'), '');
      return int.tryParse(num) ?? 0;
    }).toList();

    if (parts.length >= 3) {
      return parts[0] * 10000 + parts[1] * 100 + parts[2];
    }
    return 0;
  }

  static Map<String, String> _parseReleaseNotes(String body) {
    final notes = <String, String>{};

    // Try to parse multi-language format
    final sections = body.split(RegExp(r'##\s+'));

    for (final section in sections) {
      if (section.trim().isEmpty) continue;

      final lines = section.split('\n');
      final header = lines.first.trim().toLowerCase();

      String langCode = 'en';
      if (header.contains('english') || header.contains('en')) {
        langCode = 'en';
      } else if (header.contains('vietnamese') ||
          header.contains('vi') ||
          header.contains('tieng viet') ||
          header.contains('tiếng việt')) {
        langCode = 'vi';
      } else {
        continue;
      }

      final content = lines.skip(1).join('\n').trim();
      if (content.isNotEmpty) {
        notes[langCode] = content;
      }
    }

    // If no sections found, use entire body as English
    if (notes.isEmpty && body.trim().isNotEmpty) {
      notes['en'] = body.trim();
    }

    return notes;
  }

  Map<String, dynamic> toMap() => {
        'version': version,
        'buildNumber': buildNumber,
        'downloadUrl': downloadUrl,
        'apkDownloadUrl': apkDownloadUrl,
        'sha256': sha256,
        'apkSha256': apkSha256,
        'releaseNotes': releaseNotes,
        'publishedAt': publishedAt.toIso8601String(),
        'isMandatory': isMandatory,
      };

  @override
  String toString() =>
      'AppVersion(version: $version, buildNumber: $buildNumber)';
}
