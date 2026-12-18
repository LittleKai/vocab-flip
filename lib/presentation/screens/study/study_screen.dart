import 'package:flutter/material.dart';
import 'package:flutter/services.dart';
import 'package:provider/provider.dart';
import 'package:vocabflip/l10n/app_localizations.dart';
import '../../../core/theme/app_colors.dart';
import '../../../core/utils/spaced_repetition.dart';
import '../../../data/services/tts_service.dart';
import '../../../core/constants/supported_languages.dart';
import '../../providers/study_provider.dart';
import '../../providers/deck_provider.dart';
import '../../widgets/flashcard/flip_card.dart';
import '../../widgets/flashcard/multiple_choice_card.dart';
import '../../widgets/flashcard/writing_practice_card.dart';
import '../../widgets/dialogs/standard_dialog.dart';
import '../../providers/stroke_practice_provider.dart';

export '../../providers/study_provider.dart' show StudyMode;

class StudyScreen extends StatefulWidget {
  final String deckId;

  const StudyScreen({super.key, required this.deckId});

  @override
  State<StudyScreen> createState() => _StudyScreenState();
}

class _StudyScreenState extends State<StudyScreen> {
  final FlipCardController _flipController = FlipCardController();
  final TtsService _ttsService = TtsService();
  final FocusNode _studyFocusNode = FocusNode(debugLabel: 'study_shortcuts');
  StudyMode _currentMode = StudyMode.classic;

  @override
  void initState() {
    super.initState();
    _ttsService.init();
    WidgetsBinding.instance.addPostFrameCallback((_) {
      if (!mounted) return;
      _startSession();
      context.read<DeckProvider>().selectDeck(widget.deckId);
    });
  }

  @override
  void dispose() {
    _studyFocusNode.dispose();
    _ttsService.dispose();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) {
    final l10n = AppLocalizations.of(context)!;

    return Consumer3<StudyProvider, DeckProvider, StrokePracticeProvider>(
      builder: (context, studyProvider, deckProvider, strokeProvider, child) {
        final deck = deckProvider.selectedDeck;

        return PopScope(
          canPop: !studyProvider.isSubmitting &&
              (studyProvider.state == StudyState.idle ||
                  studyProvider.state == StudyState.completed),
          onPopInvokedWithResult: (didPop, result) {
            if (didPop) return;
            _confirmExit(context, studyProvider);
          },
          child: Scaffold(
            appBar: AppBar(
              title: Text(deck?.name ?? l10n.study),
              leading: IconButton(
                icon: const Icon(Icons.close),
                onPressed: studyProvider.isSubmitting
                    ? null
                    : () => _confirmExit(context, studyProvider),
              ),
              actions: [
                if (studyProvider.state == StudyState.studying ||
                    studyProvider.state == StudyState.showingAnswer) ...[
                  PopupMenuButton<StudyMode>(
                    enabled: !studyProvider.isSubmitting,
                    icon: const Icon(Icons.tune),
                    tooltip: l10n.studyMode,
                    onSelected: (StudyMode mode) {
                      if (studyProvider.isSubmitting) return;
                      setState(() {
                        _currentMode = mode;
                      });
                      if (mode == StudyMode.writingPractice &&
                          studyProvider.currentCard != null) {
                        strokeProvider.loadForCard(
                          text: studyProvider.currentCard!.front,
                          sourceLanguage: deck?.sourceLanguage ?? '',
                        );
                      }
                    },
                    itemBuilder: (BuildContext context) =>
                        <PopupMenuEntry<StudyMode>>[
                      PopupMenuItem<StudyMode>(
                        value: StudyMode.classic,
                        child: Text(l10n.classicFlip),
                      ),
                      PopupMenuItem<StudyMode>(
                        value: StudyMode.multipleChoice,
                        child: Text(l10n.multipleChoice),
                      ),
                      if (deck?.sourceLanguage == 'ja' ||
                          deck?.sourceLanguage == 'zh')
                        PopupMenuItem<StudyMode>(
                          value: StudyMode.writingPractice,
                          child: Text(l10n.writingPractice),
                        ),
                    ],
                  ),
                  Container(
                    margin:
                        const EdgeInsets.symmetric(horizontal: 4, vertical: 8),
                    decoration: BoxDecoration(
                      color: studyProvider.isShuffleMode
                          ? AppColors.primary.withValues(alpha: 0.2)
                          : Colors.grey.withValues(alpha: 0.2),
                      borderRadius: BorderRadius.circular(8),
                    ),
                    child: IconButton(
                      icon: Icon(
                        studyProvider.isShuffleMode
                            ? Icons.shuffle
                            : Icons.format_list_numbered,
                        color: studyProvider.isShuffleMode
                            ? AppColors.primary
                            : Colors.grey,
                      ),
                      onPressed: studyProvider.isSubmitting
                          ? null
                          : () {
                              studyProvider.toggleShuffleMode();
                            },
                      tooltip: studyProvider.isShuffleMode
                          ? l10n.shuffle
                          : 'Sequential',
                    ),
                  ),
                  IconButton(
                    icon: const Icon(Icons.skip_next),
                    onPressed: studyProvider.isSubmitting
                        ? null
                        : () {
                            studyProvider.skipCard();
                            if (_currentMode == StudyMode.writingPractice &&
                                studyProvider.currentCard != null) {
                              strokeProvider.loadForCard(
                                text: studyProvider.currentCard!.front,
                                sourceLanguage: deck?.sourceLanguage ?? '',
                              );
                            }
                          },
                    tooltip: l10n.skip,
                  ),
                ],
              ],
            ),
            body: _buildBody(context, studyProvider, deck),
          ),
        );
      },
    );
  }

  Widget _buildBody(
    BuildContext context,
    StudyProvider provider,
    dynamic deck,
  ) {
    final l10n = AppLocalizations.of(context)!;

    switch (provider.state) {
      case StudyState.idle:
      case StudyState.loading:
        return const Center(child: CircularProgressIndicator());

      case StudyState.studying:
      case StudyState.showingAnswer:
        return _buildStudyView(context, provider, deck);

      case StudyState.completed:
        return _buildCompletedView(context, provider);

      case StudyState.error:
        return Center(
          child: Column(
            mainAxisAlignment: MainAxisAlignment.center,
            children: [
              const Icon(Icons.error_outline, size: 64, color: AppColors.error),
              const SizedBox(height: 16),
              Text(l10n.anError),
              const SizedBox(height: 16),
              ElevatedButton(
                onPressed: () => _startSession(),
                child: Text(l10n.tryAgain),
              ),
            ],
          ),
        );
    }
  }

  Widget _buildStudyView(
    BuildContext context,
    StudyProvider provider,
    dynamic deck,
  ) {
    final l10n = AppLocalizations.of(context)!;
    final card = provider.currentCard;
    if (card == null) return const SizedBox.shrink();
    final isWideScreen = MediaQuery.sizeOf(context).width >= 600;

    return CallbackShortcuts(
      bindings: <ShortcutActivator, VoidCallback>{
        const SingleActivator(LogicalKeyboardKey.space): () =>
            _handleFlipShortcut(provider, deck),
        const SingleActivator(LogicalKeyboardKey.digit1): () =>
            _handleRateShortcut(provider, ReviewRating.again),
        const SingleActivator(LogicalKeyboardKey.digit2): () =>
            _handleRateShortcut(provider, ReviewRating.hard),
        const SingleActivator(LogicalKeyboardKey.digit3): () =>
            _handleRateShortcut(provider, ReviewRating.good),
        const SingleActivator(LogicalKeyboardKey.digit4): () =>
            _handleRateShortcut(provider, ReviewRating.easy),
        const SingleActivator(LogicalKeyboardKey.keyR): () =>
            _handleSpeakShortcut(provider, deck),
      },
      child: Focus(
        focusNode: _studyFocusNode,
        autofocus: true,
        child: Column(
          children: [
            // Progress bar
            LinearProgressIndicator(
              value: provider.progress,
              backgroundColor: Colors.grey.shade200,
              valueColor:
                  const AlwaysStoppedAnimation<Color>(AppColors.primary),
            ),

            if (provider.isPracticeMode)
              Container(
                width: double.infinity,
                margin: const EdgeInsets.fromLTRB(16, 8, 16, 0),
                padding:
                    const EdgeInsets.symmetric(horizontal: 12, vertical: 8),
                decoration: BoxDecoration(
                  color: AppColors.warning.withValues(alpha: 0.14),
                  borderRadius: BorderRadius.circular(10),
                  border: Border.all(
                    color: AppColors.warning.withValues(alpha: 0.4),
                  ),
                ),
                child: Row(
                  children: [
                    const Icon(
                      Icons.school_outlined,
                      size: 18,
                      color: AppColors.warning,
                    ),
                    const SizedBox(width: 8),
                    Expanded(
                      child: Wrap(
                        spacing: 8,
                        runSpacing: 2,
                        crossAxisAlignment: WrapCrossAlignment.center,
                        children: [
                          Text(
                            l10n.practiceMode,
                            style: Theme.of(context)
                                .textTheme
                                .labelLarge
                                ?.copyWith(
                                  fontWeight: FontWeight.bold,
                                  color: AppColors.warning,
                                ),
                          ),
                          Text(
                            l10n.practiceModeNotice,
                            style: Theme.of(context).textTheme.bodySmall,
                          ),
                        ],
                      ),
                    ),
                  ],
                ),
              ),

            // Stats bar with pronunciation button
            Padding(
              padding: const EdgeInsets.symmetric(horizontal: 16, vertical: 8),
              child: Row(
                children: [
                  // Pronunciation button
                  IconButton(
                    onPressed: () => _speakWord(
                      card.front,
                      deck?.sourceLanguage ?? 'en',
                    ),
                    icon: const Icon(Icons.volume_up),
                    iconSize: 28,
                    color: AppColors.primary,
                  ),
                  const Spacer(),
                  _StatChip(
                    icon: Icons.check_circle,
                    label: '${provider.cardsCorrect}',
                    color: AppColors.success,
                  ),
                  const SizedBox(width: 16),
                  _StatChip(
                    icon: Icons.cancel,
                    label: '${provider.cardsIncorrect}',
                    color: AppColors.error,
                  ),
                  const SizedBox(width: 16),
                  _StatChip(
                    icon: Icons.pending,
                    label: '${provider.cardsRemaining}',
                    color: AppColors.warning,
                  ),
                ],
              ),
            ),

            // Flashcard
            Expanded(
              child: Padding(
                padding: const EdgeInsets.symmetric(horizontal: 24),
                child: _buildCardWidget(context, provider, deck),
              ),
            ),

            // Action buttons
            SafeArea(
              top: false,
              child: Padding(
                padding: const EdgeInsets.all(24),
                child: Column(
                  mainAxisSize: MainAxisSize.min,
                  children: [
                    if (_currentMode == StudyMode.classic)
                      provider.state == StudyState.studying
                          ? SizedBox(
                              width: double.infinity,
                              child: ElevatedButton(
                                onPressed: provider.isSubmitting
                                    ? null
                                    : () =>
                                        _revealClassicAnswer(provider, deck),
                                child: Padding(
                                  padding: const EdgeInsets.all(16),
                                  child: Text(l10n.showAnswer),
                                ),
                              ),
                            )
                          : _buildRatingButtons(context, provider),
                    if (isWideScreen) ...[
                      const SizedBox(height: 10),
                      Text(
                        l10n.keyboardShortcutsHint,
                        textAlign: TextAlign.center,
                        style: Theme.of(context).textTheme.bodySmall?.copyWith(
                              color: Theme.of(context)
                                  .colorScheme
                                  .onSurfaceVariant,
                            ),
                      ),
                    ],
                  ],
                ),
              ),
            ),
          ],
        ),
      ),
    );
  }

  bool _isTextInputFocused() {
    final focusWidget = FocusManager.instance.primaryFocus?.context?.widget;
    return focusWidget is EditableText;
  }

  void _revealClassicAnswer(StudyProvider provider, dynamic deck) {
    if (provider.isSubmitting || provider.state != StudyState.studying) return;
    final card = provider.currentCard;
    provider.showAnswer();
    if (card != null && deck?.autoPlayTtsOnFlip == true) {
      _speakWord(card.front, deck?.sourceLanguage ?? 'en');
    }
  }

  void _handleFlipShortcut(StudyProvider provider, dynamic deck) {
    if (_isTextInputFocused() ||
        ModalRoute.of(context)?.isCurrent == false ||
        provider.isSubmitting ||
        _currentMode != StudyMode.classic ||
        provider.state != StudyState.studying) {
      return;
    }
    _revealClassicAnswer(provider, deck);
  }

  void _handleRateShortcut(StudyProvider provider, ReviewRating rating) {
    if (_isTextInputFocused() ||
        ModalRoute.of(context)?.isCurrent == false ||
        provider.isSubmitting ||
        _currentMode != StudyMode.classic ||
        provider.state != StudyState.showingAnswer) {
      return;
    }
    _rateCard(provider, rating);
  }

  void _handleSpeakShortcut(StudyProvider provider, dynamic deck) {
    if (_isTextInputFocused() || ModalRoute.of(context)?.isCurrent == false) {
      return;
    }
    final card = provider.currentCard;
    if (card == null) return;
    _speakWord(card.front, deck?.sourceLanguage ?? 'en');
  }

  Widget _buildCardWidget(
    BuildContext context,
    StudyProvider provider,
    dynamic deck,
  ) {
    final card = provider.currentCard;
    if (card == null) return const SizedBox.shrink();
    final attempt = provider.attempt;

    switch (_currentMode) {
      case StudyMode.multipleChoice:
        return MultipleChoiceCard(
          key: ValueKey(provider.attempt),
          card: card,
          allCards: provider.studyQueue,
          onAnswerSelected: (isCorrect) {
            _rateCard(
                provider, isCorrect ? ReviewRating.good : ReviewRating.again,
                attempt: attempt);
          },
        );
      case StudyMode.writingPractice:
        return WritingPracticeCard(
          key: ValueKey(provider.attempt),
          card: card,
          onComplete: (rating) {
            _rateCard(provider, rating, attempt: attempt);
          },
        );
      case StudyMode.classic:
        final l10n = AppLocalizations.of(context)!;
        final isShowingAnswer = provider.state == StudyState.showingAnswer;
        return Semantics(
          button: true,
          label: isShowingAnswer
              ? '${l10n.back}: ${card.back}'
              : '${l10n.front}: ${card.front}',
          hint: isShowingAnswer ? null : l10n.flipCard,
          child: FlipCard(
            key: ValueKey(provider.attempt),
            controller: _flipController,
            isFlipped: isShowingAnswer,
            onFlip: () {
              // Only trigger on first flip (front to back)
              _revealClassicAnswer(provider, deck);
            },
            front: FlashcardFace(
              text: card.front,
              phonetic: card.frontPhonetic,
              imageUrl: card.effectiveFrontImageUrl,
              isFront: true,
              onAudioPlay: () => _speakWord(
                card.front,
                deck?.sourceLanguage ?? 'en',
              ),
            ),
            back: FlashcardFace(
              text: card.back,
              subtitle: card.example,
              imageUrl: card.effectiveBackImageUrl,
              isFront: false,
              // Only speak word, not meaning
              onAudioPlay: () => _speakWord(
                card.front,
                deck?.sourceLanguage ?? 'en',
              ),
            ),
          ),
        );
    }
  }

  Widget _buildRatingButtons(BuildContext context, StudyProvider provider) {
    final l10n = AppLocalizations.of(context)!;
    final intervals =
        provider.isPracticeMode ? const <ReviewRating, int>{} : provider.getIntervalPreviews();

    return Row(
      children: [
        Expanded(
          child: _RatingButton(
            label: l10n.again,
            interval: provider.isPracticeMode
                ? null
                : (intervals[ReviewRating.again] ?? 1),
            color: AppColors.ratingAgain,
            onPressed: provider.isSubmitting
                ? null
                : () => _rateCard(provider, ReviewRating.again),
          ),
        ),
        const SizedBox(width: 12),
        Expanded(
          child: _RatingButton(
            label: l10n.hard,
            interval: provider.isPracticeMode
                ? null
                : (intervals[ReviewRating.hard] ?? 1),
            color: AppColors.ratingHard,
            onPressed: provider.isSubmitting
                ? null
                : () => _rateCard(provider, ReviewRating.hard),
          ),
        ),
        const SizedBox(width: 12),
        Expanded(
          child: _RatingButton(
            label: l10n.good,
            interval: provider.isPracticeMode
                ? null
                : (intervals[ReviewRating.good] ?? 1),
            color: AppColors.ratingGood,
            onPressed: provider.isSubmitting
                ? null
                : () => _rateCard(provider, ReviewRating.good),
          ),
        ),
        const SizedBox(width: 12),
        Expanded(
          child: _RatingButton(
            label: l10n.easy,
            interval: provider.isPracticeMode
                ? null
                : (intervals[ReviewRating.easy] ?? 1),
            color: AppColors.ratingEasy,
            onPressed: provider.isSubmitting
                ? null
                : () => _rateCard(provider, ReviewRating.easy),
          ),
        ),
      ],
    );
  }

  void _rateCard(StudyProvider provider, ReviewRating rating,
      {int? attempt}) async {
    final ratedAttempt = attempt ?? provider.attempt;
    if (provider.isSubmitting || ratedAttempt != provider.attempt) return;
    await provider.rateCard(rating, attempt: ratedAttempt);

    if (!mounted || ratedAttempt == provider.attempt) return;

    _flipController.reset();

    _loadWritingCard(provider);

    if (provider.isFatigued) {
      provider.resetFatigue();
      final l10n = AppLocalizations.of(context)!;
      showStandardDialog(
        context: context,
        title: l10n.brainFatigueDetected,
        content: l10n.brainFatigueDesc,
        secondaryButtonText: l10n.keepGoing,
        primaryButtonText: l10n.takeABreak,
        onPrimaryPressed: () {
          Navigator.of(context)
              .pop(); // Go back to deck list or previous screen
        },
      );
    }
  }

  Future<void> _startSession({bool forceReload = false}) async {
    final provider = context.read<StudyProvider>();
    if (provider.isSubmitting) return;
    await provider.startStudySession(widget.deckId, forceReload: forceReload);
    if (!mounted) return;
    _flipController.reset();
    _loadWritingCard(provider);
  }

  Future<void> _startPracticeSession() async {
    final provider = context.read<StudyProvider>();
    if (provider.isSubmitting) return;
    await provider.startPracticeSession(widget.deckId, mode: _currentMode);
    if (!mounted) return;
    _flipController.reset();
    _loadWritingCard(provider);
  }

  void _loadWritingCard(StudyProvider provider) {
    if (_currentMode != StudyMode.writingPractice ||
        provider.state != StudyState.studying ||
        provider.currentCard == null) {
      return;
    }
    final deck = context.read<DeckProvider>().selectedDeck;
    context.read<StrokePracticeProvider>().loadForCard(
          text: provider.currentCard!.front,
          sourceLanguage: deck?.sourceLanguage ?? '',
        );
  }

  Widget _buildCompletedView(BuildContext context, StudyProvider provider) {
    final l10n = AppLocalizations.of(context)!;
    final session = provider.currentSession;

    if (provider.isAllCaughtUp && provider.cardsStudied == 0) {
      return Center(
        child: Padding(
          padding: const EdgeInsets.all(32),
          child: Column(
            mainAxisAlignment: MainAxisAlignment.center,
            children: [
              Container(
                width: 100,
                height: 100,
                decoration: BoxDecoration(
                  color: AppColors.success.withValues(alpha: 0.2),
                  shape: BoxShape.circle,
                ),
                child: const Icon(
                  Icons.check_circle_outline,
                  size: 48,
                  color: AppColors.success,
                ),
              ),
              const SizedBox(height: 24),
              Text(
                l10n.allCaughtUpTitle,
                textAlign: TextAlign.center,
                style: Theme.of(context).textTheme.headlineMedium?.copyWith(
                      fontWeight: FontWeight.bold,
                    ),
              ),
              const SizedBox(height: 12),
              Text(
                l10n.allCaughtUpSubtitle,
                textAlign: TextAlign.center,
                style: Theme.of(context).textTheme.bodyLarge?.copyWith(
                      color: Theme.of(context).colorScheme.onSurfaceVariant,
                    ),
              ),
              const SizedBox(height: 32),
              Row(
                mainAxisAlignment: MainAxisAlignment.center,
                children: [
                  OutlinedButton(
                    onPressed: provider.isSubmitting
                        ? null
                        : () {
                            provider.reset();
                            Navigator.pop(context);
                          },
                    child: Text(l10n.done),
                  ),
                  const SizedBox(width: 16),
                  ElevatedButton(
                    onPressed: provider.isSubmitting
                        ? null
                        : () => _startPracticeSession(),
                    child: Text(l10n.practiceAnyway),
                  ),
                ],
              ),
            ],
          ),
        ),
      );
    }

    return Center(
      child: Padding(
        padding: const EdgeInsets.all(32),
        child: Column(
          mainAxisAlignment: MainAxisAlignment.center,
          children: [
            Container(
              width: 100,
              height: 100,
              decoration: BoxDecoration(
                color: AppColors.success.withValues(alpha: 0.2),
                shape: BoxShape.circle,
              ),
              child: const Icon(
                Icons.celebration,
                size: 48,
                color: AppColors.success,
              ),
            ),
            const SizedBox(height: 24),
            Text(
              l10n.studyComplete,
              style: Theme.of(context).textTheme.headlineMedium?.copyWith(
                    fontWeight: FontWeight.bold,
                  ),
            ),
            if (provider.isPracticeMode) ...[
              const SizedBox(height: 8),
              Text(
                l10n.practiceModeNotice,
                textAlign: TextAlign.center,
                style: Theme.of(context).textTheme.bodyMedium?.copyWith(
                      color: AppColors.warning,
                    ),
              ),
            ],
            const SizedBox(height: 32),
            _ResultCard(
              label: l10n.cardsStudied,
              value: '${provider.cardsStudied}',
              icon: Icons.style,
            ),
            const SizedBox(height: 12),
            _ResultCard(
              label: l10n.accuracy,
              value: '${provider.accuracy.toStringAsFixed(1)}%',
              icon: Icons.check_circle,
              color: AppColors.success,
            ),
            const SizedBox(height: 12),
            if (session != null)
              _ResultCard(
                label: l10n.time,
                value: _formatDuration(session.duration),
                icon: Icons.timer,
              ),
            const SizedBox(height: 32),
            Row(
              mainAxisAlignment: MainAxisAlignment.center,
              children: [
                OutlinedButton(
                  onPressed: provider.isSubmitting
                      ? null
                      : () {
                          provider.reset();
                          Navigator.pop(context);
                        },
                  child: Text(l10n.done),
                ),
                const SizedBox(width: 16),
                ElevatedButton(
                  onPressed: provider.isSubmitting
                      ? null
                      : () => provider.isPracticeMode
                          ? _startPracticeSession()
                          : _startSession(forceReload: true),
                  child: Text(
                    provider.isPracticeMode
                        ? l10n.practiceAnyway
                        : l10n.studyAgain,
                  ),
                ),
              ],
            ),
          ],
        ),
      ),
    );
  }

  String _formatDuration(Duration duration) {
    final minutes = duration.inMinutes;
    final seconds = duration.inSeconds % 60;
    return '${minutes}m ${seconds}s';
  }

  Future<void> _speakWord(String text, String langCode) async {
    await _ttsService.speak(
      text,
      language: SupportedLanguage.fromCode(langCode),
    );
  }

  void _confirmExit(BuildContext context, StudyProvider provider) {
    if (provider.isSubmitting) return;
    final l10n = AppLocalizations.of(context)!;

    if (provider.cardsStudied == 0) {
      provider.reset();
      WidgetsBinding.instance.addPostFrameCallback((_) {
        if (context.mounted) Navigator.pop(context);
      });
      return;
    }

    showStandardDialog(
      context: context,
      title: l10n.endSession,
      content: l10n.progressSaved,
      secondaryButtonText: l10n.continueSession,
      primaryButtonText: l10n.endSession,
      onPrimaryPressed: () async {
        if (provider.isSubmitting) return;
        await provider.saveAndCompleteSession();
        if (context.mounted) {
          Navigator.pop(context);
        }
      },
    );
  }
}

class _StatChip extends StatelessWidget {
  final IconData icon;
  final String label;
  final Color color;

  const _StatChip({
    required this.icon,
    required this.label,
    required this.color,
  });

  @override
  Widget build(BuildContext context) {
    return Row(
      mainAxisSize: MainAxisSize.min,
      children: [
        Icon(icon, size: 20, color: color),
        const SizedBox(width: 4),
        Text(
          label,
          style: TextStyle(
            color: color,
            fontWeight: FontWeight.bold,
          ),
        ),
      ],
    );
  }
}

class _RatingButton extends StatelessWidget {
  final String label;
  final int? interval;
  final Color color;
  final VoidCallback? onPressed;

  const _RatingButton({
    required this.label,
    required this.interval,
    required this.color,
    required this.onPressed,
  });

  @override
  Widget build(BuildContext context) {
    final intervalText = interval != null ? _formatInterval(interval!) : null;
    final semanticsLabel =
        intervalText != null ? '$label, $intervalText' : label;

    return Semantics(
      button: true,
      label: semanticsLabel,
      child: ElevatedButton(
        onPressed: onPressed,
        style: ElevatedButton.styleFrom(
          backgroundColor: color.withValues(alpha: 0.15),
          foregroundColor: color,
          elevation: 0,
          padding: const EdgeInsets.symmetric(vertical: 20),
          shape: RoundedRectangleBorder(
            borderRadius: BorderRadius.circular(20),
          ),
        ),
        child: Column(
          mainAxisSize: MainAxisSize.min,
          children: [
            Text(
              label,
              style: TextStyle(
                fontWeight: FontWeight.w800,
                color: color,
                fontSize: 16,
              ),
            ),
            if (intervalText != null) ...[
              const SizedBox(height: 4),
              Text(
                intervalText,
                style: TextStyle(
                  fontSize: 12,
                  fontWeight: FontWeight.w600,
                  color: color.withValues(alpha: 0.7),
                ),
              ),
            ],
          ],
        ),
      ),
    );
  }

  String _formatInterval(int days) {
    if (days < 1) return '<1d';
    if (days == 1) return '1d';
    if (days < 30) return '${days}d';
    if (days < 365) return '${(days / 30).round()}mo';
    return '${(days / 365).round()}y';
  }
}

class _ResultCard extends StatelessWidget {
  final String label;
  final String value;
  final IconData icon;
  final Color? color;

  const _ResultCard({
    required this.label,
    required this.value,
    required this.icon,
    this.color,
  });

  @override
  Widget build(BuildContext context) {
    return Container(
      width: double.infinity,
      padding: const EdgeInsets.all(16),
      decoration: BoxDecoration(
        color: (color ?? AppColors.primary).withValues(alpha: 0.1),
        borderRadius: BorderRadius.circular(12),
      ),
      child: Row(
        children: [
          Icon(icon, color: color ?? AppColors.primary),
          const SizedBox(width: 12),
          Text(label),
          const Spacer(),
          Text(
            value,
            style: Theme.of(context).textTheme.titleLarge?.copyWith(
                  fontWeight: FontWeight.bold,
                  color: color ?? AppColors.primary,
                ),
          ),
        ],
      ),
    );
  }
}
