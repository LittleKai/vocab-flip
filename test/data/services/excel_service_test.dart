import 'dart:typed_data';

import 'package:excel/excel.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:vocabflip/data/models/deck.dart';
import 'package:vocabflip/data/models/flashcard.dart';
import 'package:vocabflip/data/services/excel_service.dart';

void main() {
  final service = ExcelService();
  final deck = Deck(
    id: 'deck-excel-1',
    name: 'Core Vocab',
    sourceLanguage: 'en',
    targetLanguage: 'vi',
  );

  test('encodeDeckToExcelBytes -> importExcelBytes round-trips new cards (en & vi)',
      () {
    final sourceCards = [
      Flashcard(
        id: 'card-1',
        deckId: deck.id,
        front: 'ephemeral',
        frontPhonetic: '/ɪˈfem.ər.əl/',
        back: 'ngắn ngủi',
        example: 'Fame is ephemeral.',
        notes: 'GRE word',
        tags: ['adj', 'formal'],
        frontImageUrl: 'https://example.org/ephemeral.jpg',
      ),
      Flashcard(
        id: 'card-2',
        deckId: deck.id,
        front: 'lucid',
        back: 'rõ ràng',
        tags: ['adj'],
      ),
    ];

    for (final locale in ['en', 'vi']) {
      final bytes = service.encodeDeckToExcelBytes(
        deck,
        sourceCards,
        locale: locale,
      );
      expect(bytes, isNotNull);
      expect(bytes!, isNotEmpty);

      final result = service.importExcelBytes(bytes, deck, const []);
      expect(result, isNotNull);
      expect(result!.errors, isEmpty);
      expect(result.deckIdFromFile, deck.id);
      expect(result.deckNameFromFile, deck.name);
      expect(result.updatedCards, isEmpty);
      expect(result.newCards.length, 2);

      final first = result.newCards.first;
      expect(first.front, 'ephemeral');
      expect(first.frontPhonetic, '/ɪˈfem.ər.əl/');
      expect(first.back, 'ngắn ngủi');
      expect(first.example, 'Fame is ephemeral.');
      expect(first.notes, 'GRE word');
      expect(first.tags, ['adj', 'formal']);
      expect(first.imageUrl, 'https://example.org/ephemeral.jpg');
    }
  });

  test('importExcelBytes updates existing cards while preserving FSRS & SM-2 fields',
      () {
    final nextReview = DateTime(2026, 12, 25, 10, 0);
    final lastReview = DateTime(2026, 12, 18, 9, 0);
    final existing = Flashcard(
      id: 'existing-card-id',
      deckId: deck.id,
      front: 'Serene',
      back: 'old meaning',
      easinessFactor: 2.35,
      interval: 14,
      repetitions: 5,
      lapses: 1,
      stability: 12.75,
      difficulty: 4.2,
      fsrsState: 2,
      fsrsStep: 0,
      nextReviewDate: nextReview,
      lastReviewDate: lastReview,
    );

    final updatedExportCard = Flashcard(
      deckId: deck.id,
      front: 'serene',
      frontPhonetic: '/səˈriːn/',
      back: 'thanh bình',
      example: 'A serene morning.',
      notes: 'updated note',
      tags: ['calm'],
    );
    final brandNewCard = Flashcard(
      deckId: deck.id,
      front: 'vivid',
      back: 'sống động',
    );

    final bytes = service.encodeDeckToExcelBytes(
      deck,
      [updatedExportCard, brandNewCard],
    )!;
    final result = service.importExcelBytes(bytes, deck, [existing])!;

    expect(result.errors, isEmpty);
    expect(result.newCards.map((c) => c.front), ['vivid']);
    expect(result.updatedCards.length, 1);

    final updated = result.updatedCards.single;
    expect(updated.id, 'existing-card-id');
    expect(updated.back, 'thanh bình');
    expect(updated.frontPhonetic, '/səˈriːn/');
    expect(updated.example, 'A serene morning.');
    expect(updated.notes, 'updated note');
    expect(updated.tags, ['calm']);
    // FSRS & SM-2 fields must be preserved verbatim.
    expect(updated.easinessFactor, 2.35);
    expect(updated.interval, 14);
    expect(updated.repetitions, 5);
    expect(updated.lapses, 1);
    expect(updated.stability, 12.75);
    expect(updated.difficulty, 4.2);
    expect(updated.fsrsState, 2);
    expect(updated.fsrsStep, 0);
    expect(updated.nextReviewDate, nextReview);
    expect(updated.lastReviewDate, lastReview);
  });

  test('importExcelBytes deduplicates repeated words case-insensitively', () {
    final existing = Flashcard(
      id: 'existing-1',
      deckId: deck.id,
      front: 'Alpha',
      back: 'old alpha',
      stability: 5.5,
    );

    final excel = Excel.createExcel();
    final sheet = excel['Sheet1'];
    sheet.appendRow(
        ['Word (*)', 'Phonetic', 'Meaning (*)'].map(TextCellValue.new).toList());
    sheet.appendRow(['alpha', '', 'first update'].map(TextCellValue.new).toList());
    sheet.appendRow(['ALPHA', '', 'final update'].map(TextCellValue.new).toList());
    sheet.appendRow(['beta', '', 'first beta'].map(TextCellValue.new).toList());
    sheet.appendRow(['Beta', '', 'final beta'].map(TextCellValue.new).toList());

    final bytes = Uint8List.fromList(excel.encode()!);
    final result = service.importExcelBytes(bytes, deck, [existing])!;

    expect(result.errors, isEmpty);
    expect(result.updatedCards.length, 1);
    expect(result.updatedCards.single.id, 'existing-1');
    expect(result.updatedCards.single.back, 'final update');
    expect(result.updatedCards.single.stability, 5.5);

    expect(result.newCards.length, 1);
    expect(result.newCards.single.front, 'Beta');
    expect(result.newCards.single.back, 'final beta');
  });

  test('importExcelBytes returns null safely for empty or invalid bytes', () {
    expect(service.importExcelBytes(Uint8List(0), deck, const []), isNull);
    expect(
      service.importExcelBytes(
        Uint8List.fromList([0x00, 0x01, 0x02, 0xFF, 0xFE, 0x42]),
        deck,
        const [],
      ),
      isNull,
    );
  });
}
