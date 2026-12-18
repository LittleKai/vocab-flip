import 'dart:io';

import 'package:flutter/foundation.dart';
import 'package:flutter/services.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:shared_preferences/shared_preferences.dart';
import 'package:vocabflip/core/constants/supported_languages.dart';
import 'package:vocabflip/data/services/tts_service.dart';

void main() {
  TestWidgetsFlutterBinding.ensureInitialized();

  group('TtsService privacy', () {
    test('source file contains zero bare print() calls and never interpolates spoken text', () {
      final source = File('lib/data/services/tts_service.dart').readAsStringSync();

      // Match bare print(...) calls (not debugPrint(...) or method calls).
      final barePrintMatches = RegExp(r'(?<![\w.])print\s*\(').allMatches(source);
      expect(
        barePrintMatches,
        isEmpty,
        reason: 'tts_service.dart must not contain bare print() calls',
      );

      // Ensure no debugPrint call logs the spoken text variable.
      final debugPrintCalls = RegExp(r'debugPrint\([^;]*\);').allMatches(source);
      for (final match in debugPrintCalls) {
        final call = match.group(0)!;
        expect(
          call.contains(r'$text') || call.contains(r'${text'),
          isFalse,
          reason: 'debugPrint must never log user card text: $call',
        );
      }
    });

    test('speak() never logs user card content on success or error', () async {
      const secretCardText = 'PRIVATE_CARD_SECRET_49281';
      final logs = <String>[];
      final originalDebugPrint = debugPrint;
      debugPrint = (String? message, {int? wrapWidth}) {
        if (message != null) logs.add(message);
      };

      SharedPreferences.setMockInitialValues({});
      var failSpeak = false;
      TestDefaultBinaryMessengerBinding.instance.defaultBinaryMessenger
          .setMockMethodCallHandler(
        const MethodChannel('flutter_tts'),
        (call) async {
          switch (call.method) {
            case 'getLanguages':
              return ['en-US'];
            case 'getVoices':
              return <Map<String, String>>[
                {'name': 'Test Voice', 'locale': 'en-US'},
              ];
            case 'speak':
              if (failSpeak) {
                throw PlatformException(
                  code: 'TTS_ERR',
                  message: 'Engine rejected "$secretCardText"',
                );
              }
              return 1;
            default:
              return 1;
          }
        },
      );

      addTearDown(() {
        debugPrint = originalDebugPrint;
        TestDefaultBinaryMessengerBinding.instance.defaultBinaryMessenger
            .setMockMethodCallHandler(
          const MethodChannel('flutter_tts'),
          null,
        );
      });

      final tts = TtsService();
      await tts.speak(secretCardText, language: SupportedLanguage.english);

      failSpeak = true;
      await tts.speak(secretCardText, language: SupportedLanguage.english);

      expect(logs, isNotEmpty);
      for (final line in logs) {
        expect(
          line.contains(secretCardText),
          isFalse,
          reason: 'Log line leaked user card text: $line',
        );
      }
    });
  });
}
