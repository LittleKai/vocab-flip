import 'dart:async';
import 'dart:io' show Platform;
import 'package:flutter/foundation.dart' show kIsWeb;
import 'dart:math';
import 'package:flutter/material.dart';
import '../../../core/theme/app_colors.dart';
import '../../../data/models/flashcard.dart';
import '../../../l10n/app_localizations.dart';

class MultipleChoiceCard extends StatefulWidget {
  final Flashcard card;
  final List<Flashcard> allCards;
  final Function(bool) onAnswerSelected;

  const MultipleChoiceCard({
    super.key,
    required this.card,
    required this.allCards,
    required this.onAnswerSelected,
  });

  @override
  State<MultipleChoiceCard> createState() => _MultipleChoiceCardState();
}

class _MultipleChoiceCardState extends State<MultipleChoiceCard> {
  late List<String> _options;
  int? _selectedIndex;
  bool _hasAnswered = false;
  bool _isFallbackRevealed = false;
  Timer? _answerTimer;

  @override
  void initState() {
    super.initState();
    _generateOptions();
  }

  @override
  void didUpdateWidget(MultipleChoiceCard oldWidget) {
    super.didUpdateWidget(oldWidget);
    if (oldWidget.card.id != widget.card.id) {
      _answerTimer?.cancel();
      _generateOptions();
      _selectedIndex = null;
      _hasAnswered = false;
      _isFallbackRevealed = false;
    }
  }

  void _generateOptions() {
    final correctBack = widget.card.back.trim();
    final correctNormalized = correctBack.toLowerCase();
    final seen = <String>{correctNormalized};
    final candidates = <String>[];

    for (final candidateCard in widget.allCards) {
      if (candidateCard.id == widget.card.id) continue;
      final candidateText = candidateCard.back.trim();
      if (candidateText.isEmpty) continue;
      final normalized = candidateText.toLowerCase();
      if (seen.add(normalized)) {
        candidates.add(candidateText);
      }
    }

    candidates.shuffle(Random());
    final distractors = candidates.take(3).toList();

    if (distractors.isEmpty) {
      _options = [];
      return;
    }

    _options = [...distractors, widget.card.back];
    _options.shuffle(Random());
  }

  bool _isCorrectOption(String text) {
    return text.trim().toLowerCase() == widget.card.back.trim().toLowerCase();
  }

  void _handleSelect(int index) {
    if (_hasAnswered) return;

    setState(() {
      _selectedIndex = index;
      _hasAnswered = true;
    });

    final isCorrect = _isCorrectOption(_options[index]);

    // Slight delay to show the color change before moving on
    final onAnswerSelected = widget.onAnswerSelected;
    _answerTimer = Timer(const Duration(milliseconds: 600), () {
      if (mounted) {
        onAnswerSelected(isCorrect);
      }
    });
  }

  void _handleFallbackRate(bool isCorrect) {
    if (_hasAnswered) return;
    setState(() {
      _hasAnswered = true;
    });
    widget.onAnswerSelected(isCorrect);
  }

  @override
  void dispose() {
    _answerTimer?.cancel();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) {
    final isDesktop =
        kIsWeb || Platform.isWindows || Platform.isMacOS || Platform.isLinux;
    final double questionFontSize = isDesktop ? 120.0 : 64.0;
    final double optionFontSize = isDesktop ? 22.0 : 16.0;
    final double optionNumberSize = isDesktop ? 20.0 : 14.0;
    final double optionNumberBoxSize = isDesktop ? 40.0 : 32.0;

    return Card(
      elevation: 4,
      shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(16)),
      child: SelectionArea(
        child: Padding(
          padding: const EdgeInsets.all(24.0),
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.stretch,
            children: [
              Expanded(
                flex: 2,
                child: Center(
                  child: SingleChildScrollView(
                    child: Text(
                      widget.card.front,
                      style: TextStyle(
                        fontSize: questionFontSize,
                        fontWeight: FontWeight.bold,
                        color: Theme.of(context).colorScheme.onSurface,
                        height: 1.2,
                      ),
                      textAlign: TextAlign.center,
                    ),
                  ),
                ),
              ),
              const Divider(),
              Expanded(
                flex: 4, // Gave a bit more flex to options to fit larger text
                child: _options.length < 2
                    ? _buildRecallFallback(context, optionFontSize)
                    : SingleChildScrollView(
                        child: Column(
                          mainAxisAlignment: MainAxisAlignment.center,
                          crossAxisAlignment: CrossAxisAlignment.stretch,
                          children: _options.asMap().entries.map((entry) {
                            final index = entry.key;
                            final text = entry.value;

                            final baseColors = [
                              AppColors.primary,
                              AppColors.secondary,
                              AppColors.accent,
                              Colors.purple,
                            ];
                            final optionColor =
                                baseColors[index % baseColors.length];

                            Color backgroundColor =
                                optionColor.withValues(alpha: 0.1);
                            Color textColor =
                                Theme.of(context).colorScheme.onSurface;
                            Color borderColor =
                                optionColor.withValues(alpha: 0.3);

                            if (_hasAnswered) {
                              if (_isCorrectOption(text)) {
                                backgroundColor =
                                    AppColors.success.withValues(alpha: 0.2);
                                borderColor = AppColors.success;
                                textColor = AppColors.success;
                              } else if (index == _selectedIndex) {
                                backgroundColor =
                                    AppColors.error.withValues(alpha: 0.2);
                                borderColor = AppColors.error;
                                textColor = AppColors.error;
                              } else {
                                backgroundColor = Colors.transparent;
                                borderColor = Theme.of(context)
                                    .dividerColor
                                    .withValues(alpha: 0.5);
                                textColor = Theme.of(context)
                                    .colorScheme
                                    .onSurface
                                    .withValues(alpha: 0.5);
                              }
                            }

                            return Padding(
                              padding:
                                  const EdgeInsets.symmetric(vertical: 8.0),
                              child: InkWell(
                                onTap: () => _handleSelect(index),
                                borderRadius: BorderRadius.circular(16),
                                child: Ink(
                                  decoration: BoxDecoration(
                                    color: backgroundColor,
                                    border: Border.all(
                                        color: borderColor, width: 2),
                                    borderRadius: BorderRadius.circular(16),
                                  ),
                                  child: Padding(
                                    padding: const EdgeInsets.all(16.0),
                                    child: Row(
                                      mainAxisAlignment:
                                          MainAxisAlignment.center,
                                      children: [
                                        Container(
                                          width: optionNumberBoxSize,
                                          height: optionNumberBoxSize,
                                          decoration: BoxDecoration(
                                            color: _hasAnswered
                                                ? Colors.transparent
                                                : optionColor.withValues(
                                                    alpha: 0.2),
                                            shape: BoxShape.circle,
                                            border: _hasAnswered
                                                ? null
                                                : Border.all(
                                                    color: optionColor
                                                        .withValues(
                                                            alpha: 0.5)),
                                          ),
                                          child: Center(
                                            child: Text(
                                              '${index + 1}',
                                              style: TextStyle(
                                                fontSize: optionNumberSize,
                                                fontWeight: FontWeight.bold,
                                                color: _hasAnswered
                                                    ? textColor
                                                    : optionColor,
                                              ),
                                            ),
                                          ),
                                        ),
                                        const SizedBox(width: 12),
                                        Flexible(
                                          child: Text(
                                            text,
                                            style: TextStyle(
                                              fontSize: optionFontSize,
                                              color: textColor,
                                              fontWeight: _hasAnswered &&
                                                      (_isCorrectOption(text) ||
                                                          index ==
                                                              _selectedIndex)
                                                  ? FontWeight.bold
                                                  : FontWeight.w500,
                                            ),
                                            textAlign: TextAlign.center,
                                          ),
                                        ),
                                      ],
                                    ),
                                  ),
                                ),
                              ),
                            );
                          }).toList(),
                        ),
                      ),
              ),
            ],
          ),
        ),
      ),
    );
  }

  Widget _buildRecallFallback(BuildContext context, double answerFontSize) {
    final l10n = AppLocalizations.of(context);
    final hintText = l10n?.notEnoughChoicesHint ??
        'Not enough distinct cards for multiple choice — tap to reveal answer';
    final showAnswerLabel = l10n?.showAnswer ?? 'Show Answer';
    final againLabel = l10n?.again ?? 'Again';
    final goodLabel = l10n?.good ?? 'Good';

    return Center(
      child: SingleChildScrollView(
        child: Column(
          mainAxisAlignment: MainAxisAlignment.center,
          crossAxisAlignment: CrossAxisAlignment.stretch,
          children: [
            Text(
              hintText,
              textAlign: TextAlign.center,
              style: Theme.of(context).textTheme.bodyMedium?.copyWith(
                    color: Theme.of(context).colorScheme.onSurfaceVariant,
                  ),
            ),
            const SizedBox(height: 20),
            if (!_isFallbackRevealed)
              Center(
                child: ElevatedButton(
                  onPressed: _hasAnswered
                      ? null
                      : () {
                          setState(() {
                            _isFallbackRevealed = true;
                          });
                        },
                  child: Padding(
                    padding: const EdgeInsets.symmetric(
                        horizontal: 24, vertical: 14),
                    child: Text(showAnswerLabel),
                  ),
                ),
              )
            else ...[
              Container(
                padding: const EdgeInsets.all(20),
                decoration: BoxDecoration(
                  color: AppColors.primary.withValues(alpha: 0.08),
                  borderRadius: BorderRadius.circular(16),
                  border: Border.all(
                    color: AppColors.primary.withValues(alpha: 0.3),
                  ),
                ),
                child: Text(
                  widget.card.back,
                  textAlign: TextAlign.center,
                  style: TextStyle(
                    fontSize: answerFontSize,
                    fontWeight: FontWeight.bold,
                    color: Theme.of(context).colorScheme.onSurface,
                  ),
                ),
              ),
              const SizedBox(height: 20),
              Row(
                children: [
                  Expanded(
                    child: OutlinedButton(
                      onPressed: _hasAnswered
                          ? null
                          : () => _handleFallbackRate(false),
                      style: OutlinedButton.styleFrom(
                        foregroundColor: AppColors.ratingAgain,
                        side: const BorderSide(color: AppColors.ratingAgain),
                        padding: const EdgeInsets.symmetric(vertical: 14),
                      ),
                      child: Text(againLabel),
                    ),
                  ),
                  const SizedBox(width: 12),
                  Expanded(
                    child: ElevatedButton(
                      onPressed: _hasAnswered
                          ? null
                          : () => _handleFallbackRate(true),
                      style: ElevatedButton.styleFrom(
                        backgroundColor: AppColors.ratingGood,
                        foregroundColor: Colors.white,
                        padding: const EdgeInsets.symmetric(vertical: 14),
                      ),
                      child: Text(goodLabel),
                    ),
                  ),
                ],
              ),
            ],
          ],
        ),
      ),
    );
  }
}
