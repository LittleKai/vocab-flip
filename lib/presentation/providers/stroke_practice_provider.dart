import 'package:flutter/widgets.dart';
import '../../core/utils/spaced_repetition.dart';
import '../../data/models/stroke_character.dart';
import '../../data/repositories/stroke_data_repository.dart';
import '../../data/services/stroke_validation_service.dart';

enum StrokePracticeState {
  initial,
  loading,
  error,
  ready,
}

class StrokePracticeProvider extends ChangeNotifier {
  final StrokeDataRepository _repository;
  final StrokeValidationService _validationService;

  StrokePracticeProvider({
    required StrokeDataRepository repository,
    required StrokeValidationService validationService,
  })  : _repository = repository,
        _validationService = validationService;

  StrokePracticeState _state = StrokePracticeState.initial;
  StrokePracticeState get state => _state;

  List<StrokeCharacter> _targets = [];
  List<String> _targetGraphemes = [];
  List<StrokeCharacter> _fullTargets = [];
  List<String> _fullTargetGraphemes = [];
  int _fullUnsupportedCharacterCount = 0;

  int _activeCharacterIndex = 0;
  int _supportedCharacterCount = 0;
  int _unsupportedCharacterCount = 0;
  int _totalCompletedCharacters = 0;
  int _totalMistakeCount = 0;
  bool _isWordComplete = false;
  bool _isDrillMode = false;
  Map<String, int> _missedCharacterCounts = {};
  int _practiceGeneration = 0;
  int get practiceGeneration => _practiceGeneration;

  StrokeValidationProfile _validationProfile = StrokeValidationProfile.standard;
  StrokeValidationProfile get validationProfile => _validationProfile;

  void setValidationProfile(StrokeValidationProfile profile) {
    if (_validationProfile != profile) {
      _validationProfile = profile;
      notifyListeners();
    }
  }

  StrokeCharacter? get currentCharacter =>
      _targets.isNotEmpty && _activeCharacterIndex < _targets.length
          ? _targets[_activeCharacterIndex]
          : null;

  String? get activeDisplayCharacter => _targetGraphemes.isNotEmpty &&
          _activeCharacterIndex < _targetGraphemes.length
      ? _targetGraphemes[_activeCharacterIndex]
      : null;

  int get activeCharacterIndex => _activeCharacterIndex;
  int get supportedCharacterCount => _supportedCharacterCount;
  int get unsupportedCharacterCount => _unsupportedCharacterCount;
  int get totalCompletedCharacters => _totalCompletedCharacters;
  bool get isWordComplete => _isWordComplete;
  bool get isDrillMode => _isDrillMode;
  bool get shouldSubmitRating => _isWordComplete && !_isDrillMode;
  Map<String, int> get missedCharacterCounts =>
      Map.unmodifiable(_missedCharacterCounts);
  List<String> get missedCharacters => _missedCharacterCounts.entries
      .where((entry) => entry.value > 0)
      .map((entry) => entry.key)
      .toList();
  bool get hasMissedCharacters =>
      _missedCharacterCounts.values.any((count) => count > 0);

  int _activeStrokeIndex = 0;
  int get activeStrokeIndex => _activeStrokeIndex;

  int _completedStrokeCount = 0;
  int get completedStrokeCount => _completedStrokeCount;

  int _mistakeCount = 0;
  int get mistakeCount => _mistakeCount;

  StrokeValidationResult? _lastValidationResult;
  StrokeValidationResult? get lastValidationResult => _lastValidationResult;

  int _replayKey = 0;
  int get replayKey => _replayKey;

  Future<void> loadForCard({
    required String text,
    required String sourceLanguage,
  }) async {
    final generation = ++_practiceGeneration;
    _state = StrokePracticeState.loading;
    _targets = [];
    _targetGraphemes = [];
    _fullTargets = [];
    _fullTargetGraphemes = [];
    _fullUnsupportedCharacterCount = 0;
    _activeCharacterIndex = 0;
    _supportedCharacterCount = 0;
    _unsupportedCharacterCount = 0;
    _totalCompletedCharacters = 0;
    _totalMistakeCount = 0;
    _isWordComplete = false;
    _isDrillMode = false;
    _missedCharacterCounts = {};

    _activeStrokeIndex = 0;
    _completedStrokeCount = 0;
    _mistakeCount = 0;
    _lastValidationResult = null;
    notifyListeners();

    try {
      if (text.isEmpty) {
        _state = StrokePracticeState.error;
        notifyListeners();
        return;
      }

      final targets = <StrokeCharacter>[];
      final graphemes = <String>[];
      var unsupported = 0;
      for (var char in text.characters) {
        if (char.trim().isEmpty) continue; // skip spaces
        final result = await _repository.lookupCharacter(char, sourceLanguage);
        if (generation != _practiceGeneration) return;
        if (result != null) {
          targets.add(result);
          graphemes.add(char);
        } else {
          unsupported++;
        }
      }
      _targets = targets;
      _targetGraphemes = graphemes;
      _fullTargets = List<StrokeCharacter>.of(targets);
      _fullTargetGraphemes = List<String>.of(graphemes);
      _fullUnsupportedCharacterCount = unsupported;
      _supportedCharacterCount = targets.length;
      _unsupportedCharacterCount = unsupported;

      if (_targets.isEmpty) {
        _state = StrokePracticeState.error;
      } else {
        _state = StrokePracticeState.ready;
      }
    } catch (e) {
      if (generation != _practiceGeneration) return;
      _state = StrokePracticeState.error;
    }
    notifyListeners();
  }

  Future<StrokeValidationResult> submitStroke(List<Offset> points) async {
    final generation = _practiceGeneration;
    final char = currentCharacter;
    if (char == null || _activeStrokeIndex >= char.strokes.length) {
      const result =
          StrokeValidationResult.reject(StrokeRejection.wrongOrder); // fallback
      return result;
    }

    final result = _validationService.validateStroke(
      userPoints: points,
      expectedIndex: _activeStrokeIndex,
      character: char,
      profile: _validationProfile,
    );

    _lastValidationResult = result;

    if (result.accepted) {
      _activeStrokeIndex++;
      _completedStrokeCount++;

      if (_completedStrokeCount >= char.strokes.length) {
        _totalCompletedCharacters++;
        _totalMistakeCount += _mistakeCount;

        notifyListeners(); // Show final stroke

        if (_activeCharacterIndex + 1 < _targets.length) {
          await Future.delayed(const Duration(milliseconds: 500));
          if (generation != _practiceGeneration) return result;
          _activeCharacterIndex++;
          _activeStrokeIndex = 0;
          _completedStrokeCount = 0;
          _mistakeCount = 0;
          _lastValidationResult = null;
        } else {
          _isWordComplete = true;
        }
      }
    } else {
      _mistakeCount++;
      final key = activeDisplayCharacter ?? char.character;
      _missedCharacterCounts[key] = (_missedCharacterCounts[key] ?? 0) + 1;
    }

    notifyListeners();
    return result;
  }

  void startMissedCharactersDrill() {
    final missed = missedCharacters;
    if (missed.isEmpty) return;

    final lookupTargets = _fullTargets.isNotEmpty ? _fullTargets : _targets;
    final lookupGraphemes =
        _fullTargetGraphemes.isNotEmpty ? _fullTargetGraphemes : _targetGraphemes;

    final drillTargets = <StrokeCharacter>[];
    final drillGraphemes = <String>[];
    final added = <String>{};

    for (final missedChar in missed) {
      if (!added.add(missedChar)) continue;
      final index = lookupGraphemes.indexOf(missedChar);
      if (index != -1 && index < lookupTargets.length) {
        drillTargets.add(lookupTargets[index]);
        drillGraphemes.add(lookupGraphemes[index]);
      }
    }

    if (drillTargets.isEmpty) return;

    _practiceGeneration++;
    _isDrillMode = true;
    _targets = drillTargets;
    _targetGraphemes = drillGraphemes;
    _supportedCharacterCount = drillTargets.length;
    _unsupportedCharacterCount = 0;
    _activeCharacterIndex = 0;
    _totalCompletedCharacters = 0;
    _totalMistakeCount = 0;
    _isWordComplete = false;
    _activeStrokeIndex = 0;
    _completedStrokeCount = 0;
    _mistakeCount = 0;
    _lastValidationResult = null;
    _missedCharacterCounts = {};
    _state = StrokePracticeState.ready;
    notifyListeners();
  }

  void replayCurrentStroke() {
    _replayKey++;
    notifyListeners();
  }

  void resetPractice() {
    _practiceGeneration++;
    _isDrillMode = false;
    _missedCharacterCounts = {};
    if (_fullTargets.isNotEmpty) {
      _targets = List<StrokeCharacter>.of(_fullTargets);
      _targetGraphemes = List<String>.of(_fullTargetGraphemes);
      _supportedCharacterCount = _fullTargets.length;
      _unsupportedCharacterCount = _fullUnsupportedCharacterCount;
    }
    _activeCharacterIndex = 0;
    _totalCompletedCharacters = 0;
    _totalMistakeCount = 0;
    _isWordComplete = false;

    _activeStrokeIndex = 0;
    _completedStrokeCount = 0;
    _mistakeCount = 0;
    _lastValidationResult = null;
    notifyListeners();
  }

  ReviewRating ratingForCompletion() {
    if (!_isWordComplete) {
      return ReviewRating.again;
    }

    if (_totalMistakeCount == 0) return ReviewRating.easy;
    if (_totalMistakeCount <= 2) return ReviewRating.good;
    if (_totalMistakeCount <= 5) return ReviewRating.hard;
    return ReviewRating.again;
  }

  @override
  void dispose() {
    _practiceGeneration++;
    super.dispose();
  }
}
