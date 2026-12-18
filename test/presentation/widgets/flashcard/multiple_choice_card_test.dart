import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:vocabflip/data/models/flashcard.dart';
import 'package:vocabflip/l10n/app_localizations.dart';
import 'package:vocabflip/presentation/widgets/flashcard/multiple_choice_card.dart';

void main() {
  Widget buildLocalizedApp(Widget child) => MaterialApp(
        localizationsDelegates: AppLocalizations.localizationsDelegates,
        supportedLocales: const [Locale('en')],
        home: Scaffold(body: child),
      );

  testWidgets('changing cards cancels a delayed answer from the old card',
      (tester) async {
    final a = Flashcard(id: 'a', deckId: 'deck', front: 'A', back: 'Answer A');
    final b = Flashcard(id: 'b', deckId: 'deck', front: 'B', back: 'Answer B');
    final answers = <String>[];
    Widget app(Flashcard card) => MaterialApp(
            home: Scaffold(
                body: MultipleChoiceCard(
          card: card,
          allCards: [a, b],
          onAnswerSelected: (_) => answers.add(card.id),
        )));
    await tester.pumpWidget(app(a));
    await tester.tap(find.text('Answer A'));
    await tester.pump(const Duration(milliseconds: 100));
    await tester.pumpWidget(app(b));
    await tester.pump(const Duration(milliseconds: 600));
    expect(answers, isEmpty);
    await tester.tap(find.text('Answer B'));
    await tester.pump(const Duration(milliseconds: 600));
    expect(answers, ['b']);
  });

  testWidgets('never adds dummy Distractor strings when fewer than 4 cards exist',
      (tester) async {
    final a = Flashcard(id: 'a', deckId: 'deck', front: 'A', back: 'Apple');
    final b = Flashcard(id: 'b', deckId: 'deck', front: 'B', back: 'Banana');

    await tester.pumpWidget(buildLocalizedApp(
      MultipleChoiceCard(
        card: a,
        allCards: [a, b],
        onAnswerSelected: (_) {},
      ),
    ));

    expect(find.text('Apple'), findsOneWidget);
    expect(find.text('Banana'), findsOneWidget);
    expect(find.textContaining('Distractor'), findsNothing);
    expect(find.byType(InkWell), findsNWidgets(2));
  });

  testWidgets(
      'excludes candidates matching correct answer and deduplicates case/whitespace variants',
      (tester) async {
    final target =
        Flashcard(id: 'a', deckId: 'deck', front: 'A', back: 'Apple');
    final sameAnswer =
        Flashcard(id: 'b', deckId: 'deck', front: 'A2', back: ' apple ');
    final dup1 =
        Flashcard(id: 'c', deckId: 'deck', front: 'C', back: 'Banana');
    final dup2 =
        Flashcard(id: 'd', deckId: 'deck', front: 'D', back: '  banana  ');
    final distinct =
        Flashcard(id: 'e', deckId: 'deck', front: 'E', back: 'Cherry');

    await tester.pumpWidget(buildLocalizedApp(
      MultipleChoiceCard(
        card: target,
        allCards: [target, sameAnswer, dup1, dup2, distinct],
        onAnswerSelected: (_) {},
      ),
    ));

    expect(find.text('Apple'), findsOneWidget);
    expect(find.text(' apple '), findsNothing);
    expect(find.textContaining('Distractor'), findsNothing);
    // Only 3 distinct choices: Apple, Banana (one of the variants), Cherry
    expect(find.byType(InkWell), findsNWidgets(3));
  });

  testWidgets(
      'shows localized recall reveal fallback when zero distinct distractors exist',
      (tester) async {
    final onlyCard =
        Flashcard(id: 'a', deckId: 'deck', front: '日', back: 'Sun');
    final duplicateBackCard =
        Flashcard(id: 'b', deckId: 'deck', front: '太陽', back: ' sun ');
    final results = <bool>[];

    await tester.pumpWidget(buildLocalizedApp(
      MultipleChoiceCard(
        card: onlyCard,
        allCards: [onlyCard, duplicateBackCard],
        onAnswerSelected: results.add,
      ),
    ));

    expect(
      find.text(
          'Not enough distinct cards for multiple choice — tap to reveal answer'),
      findsOneWidget,
    );
    expect(find.text('Show Answer'), findsOneWidget);
    expect(find.text('Sun'), findsNothing);
    expect(find.textContaining('Distractor'), findsNothing);

    await tester.tap(find.text('Show Answer'));
    await tester.pumpAndSettle();

    expect(find.text('Sun'), findsOneWidget);
    expect(find.text('Again'), findsOneWidget);
    expect(find.text('Good'), findsOneWidget);

    await tester.tap(find.text('Good'));
    await tester.pumpAndSettle();
    expect(results, [true]);
  });
}
