import 'dart:async';

import 'package:flutter/foundation.dart';
import 'package:flutter/widgets.dart';
import 'package:flutter_localizations/flutter_localizations.dart';
import 'package:intl/intl.dart' as intl;

import 'app_localizations_en.dart';
import 'app_localizations_vi.dart';

// ignore_for_file: type=lint

/// Callers can lookup localized strings with an instance of AppLocalizations
/// returned by `AppLocalizations.of(context)`.
///
/// Applications need to include `AppLocalizations.delegate()` in their app's
/// `localizationDelegates` list, and the locales they support in the app's
/// `supportedLocales` list. For example:
///
/// ```dart
/// import 'l10n/app_localizations.dart';
///
/// return MaterialApp(
///   localizationsDelegates: AppLocalizations.localizationsDelegates,
///   supportedLocales: AppLocalizations.supportedLocales,
///   home: MyApplicationHome(),
/// );
/// ```
///
/// ## Update pubspec.yaml
///
/// Please make sure to update your pubspec.yaml to include the following
/// packages:
///
/// ```yaml
/// dependencies:
///   # Internationalization support.
///   flutter_localizations:
///     sdk: flutter
///   intl: any # Use the pinned version from flutter_localizations
///
///   # Rest of dependencies
/// ```
///
/// ## iOS Applications
///
/// iOS applications define key application metadata, including supported
/// locales, in an Info.plist file that is built into the application bundle.
/// To configure the locales supported by your app, you’ll need to edit this
/// file.
///
/// First, open your project’s ios/Runner.xcworkspace Xcode workspace file.
/// Then, in the Project Navigator, open the Info.plist file under the Runner
/// project’s Runner folder.
///
/// Next, select the Information Property List item, select Add Item from the
/// Editor menu, then select Localizations from the pop-up menu.
///
/// Select and expand the newly-created Localizations item then, for each
/// locale your application supports, add a new item and select the locale
/// you wish to add from the pop-up menu in the Value field. This list should
/// be consistent with the languages listed in the AppLocalizations.supportedLocales
/// property.
abstract class AppLocalizations {
  AppLocalizations(String locale)
      : localeName = intl.Intl.canonicalizedLocale(locale.toString());

  final String localeName;

  static AppLocalizations? of(BuildContext context) {
    return Localizations.of<AppLocalizations>(context, AppLocalizations);
  }

  static const LocalizationsDelegate<AppLocalizations> delegate =
      _AppLocalizationsDelegate();

  /// A list of this localizations delegate along with the default localizations
  /// delegates.
  ///
  /// Returns a list of localizations delegates containing this delegate along with
  /// GlobalMaterialLocalizations.delegates.
  ///
  /// Additional delegates can be added by appending to this list in
  /// MaterialApp. This list does not have to be used at all if a custom list
  /// of delegates is preferred or required.
  static const List<LocalizationsDelegate<dynamic>> localizationsDelegates =
      <LocalizationsDelegate<dynamic>>[
    delegate,
    ...GlobalMaterialLocalizations.delegates,
  ];

  /// A list of this localizations delegate's supported locales.
  static const List<Locale> supportedLocales = <Locale>[
    Locale('en'),
    Locale('vi')
  ];

  /// No description provided for @appTitle.
  ///
  /// In en, this message translates to:
  /// **'VocabFlip'**
  String get appTitle;

  /// No description provided for @home.
  ///
  /// In en, this message translates to:
  /// **'Home'**
  String get home;

  /// No description provided for @decks.
  ///
  /// In en, this message translates to:
  /// **'Decks'**
  String get decks;

  /// No description provided for @study.
  ///
  /// In en, this message translates to:
  /// **'Study'**
  String get study;

  /// No description provided for @statistics.
  ///
  /// In en, this message translates to:
  /// **'Statistics'**
  String get statistics;

  /// No description provided for @settings.
  ///
  /// In en, this message translates to:
  /// **'Settings'**
  String get settings;

  /// No description provided for @createDeck.
  ///
  /// In en, this message translates to:
  /// **'Create Deck'**
  String get createDeck;

  /// No description provided for @editDeck.
  ///
  /// In en, this message translates to:
  /// **'Edit Deck'**
  String get editDeck;

  /// No description provided for @deleteDeck.
  ///
  /// In en, this message translates to:
  /// **'Delete Deck'**
  String get deleteDeck;

  /// No description provided for @deckName.
  ///
  /// In en, this message translates to:
  /// **'Deck Name'**
  String get deckName;

  /// No description provided for @deckDescription.
  ///
  /// In en, this message translates to:
  /// **'Description'**
  String get deckDescription;

  /// No description provided for @sourceLanguage.
  ///
  /// In en, this message translates to:
  /// **'Source Language'**
  String get sourceLanguage;

  /// No description provided for @targetLanguage.
  ///
  /// In en, this message translates to:
  /// **'Target Language'**
  String get targetLanguage;

  /// No description provided for @createFlashcard.
  ///
  /// In en, this message translates to:
  /// **'Create Flashcard'**
  String get createFlashcard;

  /// No description provided for @editFlashcard.
  ///
  /// In en, this message translates to:
  /// **'Edit Flashcard'**
  String get editFlashcard;

  /// No description provided for @deleteFlashcard.
  ///
  /// In en, this message translates to:
  /// **'Delete Flashcard'**
  String get deleteFlashcard;

  /// No description provided for @front.
  ///
  /// In en, this message translates to:
  /// **'Front'**
  String get front;

  /// No description provided for @back.
  ///
  /// In en, this message translates to:
  /// **'Back'**
  String get back;

  /// No description provided for @phonetic.
  ///
  /// In en, this message translates to:
  /// **'Phonetic'**
  String get phonetic;

  /// No description provided for @example.
  ///
  /// In en, this message translates to:
  /// **'Example'**
  String get example;

  /// No description provided for @notes.
  ///
  /// In en, this message translates to:
  /// **'Notes'**
  String get notes;

  /// No description provided for @tags.
  ///
  /// In en, this message translates to:
  /// **'Tags'**
  String get tags;

  /// No description provided for @save.
  ///
  /// In en, this message translates to:
  /// **'Save'**
  String get save;

  /// No description provided for @cancel.
  ///
  /// In en, this message translates to:
  /// **'Cancel'**
  String get cancel;

  /// No description provided for @go.
  ///
  /// In en, this message translates to:
  /// **'Go'**
  String get go;

  /// No description provided for @delete.
  ///
  /// In en, this message translates to:
  /// **'Delete'**
  String get delete;

  /// No description provided for @search.
  ///
  /// In en, this message translates to:
  /// **'Search'**
  String get search;

  /// No description provided for @searchDictionary.
  ///
  /// In en, this message translates to:
  /// **'Search Dictionary'**
  String get searchDictionary;

  /// No description provided for @autoFill.
  ///
  /// In en, this message translates to:
  /// **'Auto-fill'**
  String get autoFill;

  /// No description provided for @startStudy.
  ///
  /// In en, this message translates to:
  /// **'Start Study'**
  String get startStudy;

  /// No description provided for @continueStudy.
  ///
  /// In en, this message translates to:
  /// **'Continue Study'**
  String get continueStudy;

  /// No description provided for @review.
  ///
  /// In en, this message translates to:
  /// **'Review'**
  String get review;

  /// No description provided for @quiz.
  ///
  /// In en, this message translates to:
  /// **'Quiz'**
  String get quiz;

  /// No description provided for @again.
  ///
  /// In en, this message translates to:
  /// **'Again'**
  String get again;

  /// No description provided for @hard.
  ///
  /// In en, this message translates to:
  /// **'Hard'**
  String get hard;

  /// No description provided for @good.
  ///
  /// In en, this message translates to:
  /// **'Good'**
  String get good;

  /// No description provided for @easy.
  ///
  /// In en, this message translates to:
  /// **'Easy'**
  String get easy;

  /// No description provided for @cardsToReview.
  ///
  /// In en, this message translates to:
  /// **'Cards to Review'**
  String get cardsToReview;

  /// No description provided for @cardsLearned.
  ///
  /// In en, this message translates to:
  /// **'Cards Learned'**
  String get cardsLearned;

  /// No description provided for @totalCards.
  ///
  /// In en, this message translates to:
  /// **'Total Cards'**
  String get totalCards;

  /// No description provided for @streak.
  ///
  /// In en, this message translates to:
  /// **'Streak'**
  String get streak;

  /// No description provided for @accuracy.
  ///
  /// In en, this message translates to:
  /// **'Accuracy'**
  String get accuracy;

  /// No description provided for @studyTime.
  ///
  /// In en, this message translates to:
  /// **'Study Time'**
  String get studyTime;

  /// No description provided for @importDeck.
  ///
  /// In en, this message translates to:
  /// **'Import Deck'**
  String get importDeck;

  /// No description provided for @exportDeck.
  ///
  /// In en, this message translates to:
  /// **'Export Deck'**
  String get exportDeck;

  /// No description provided for @backup.
  ///
  /// In en, this message translates to:
  /// **'Backup'**
  String get backup;

  /// No description provided for @restore.
  ///
  /// In en, this message translates to:
  /// **'Restore'**
  String get restore;

  /// No description provided for @signIn.
  ///
  /// In en, this message translates to:
  /// **'Sign In'**
  String get signIn;

  /// No description provided for @signOut.
  ///
  /// In en, this message translates to:
  /// **'Sign Out'**
  String get signOut;

  /// No description provided for @darkMode.
  ///
  /// In en, this message translates to:
  /// **'Dark Mode'**
  String get darkMode;

  /// No description provided for @language.
  ///
  /// In en, this message translates to:
  /// **'Language'**
  String get language;

  /// No description provided for @noDecks.
  ///
  /// In en, this message translates to:
  /// **'No decks yet. Create your first deck!'**
  String get noDecks;

  /// No description provided for @noCards.
  ///
  /// In en, this message translates to:
  /// **'No cards in this deck. Add some flashcards!'**
  String get noCards;

  /// No description provided for @noCardsToReview.
  ///
  /// In en, this message translates to:
  /// **'No cards to review today. Great job!'**
  String get noCardsToReview;

  /// No description provided for @english.
  ///
  /// In en, this message translates to:
  /// **'English'**
  String get english;

  /// No description provided for @vietnamese.
  ///
  /// In en, this message translates to:
  /// **'Vietnamese'**
  String get vietnamese;

  /// No description provided for @japanese.
  ///
  /// In en, this message translates to:
  /// **'Japanese'**
  String get japanese;

  /// No description provided for @chinese.
  ///
  /// In en, this message translates to:
  /// **'Chinese'**
  String get chinese;

  /// No description provided for @displayMode.
  ///
  /// In en, this message translates to:
  /// **'Display Mode'**
  String get displayMode;

  /// No description provided for @displayModeDesc.
  ///
  /// In en, this message translates to:
  /// **'Choose which side of the card to show first'**
  String get displayModeDesc;

  /// No description provided for @frontFirst.
  ///
  /// In en, this message translates to:
  /// **'Front First'**
  String get frontFirst;

  /// No description provided for @backFirst.
  ///
  /// In en, this message translates to:
  /// **'Back First'**
  String get backFirst;

  /// No description provided for @exampleSentence.
  ///
  /// In en, this message translates to:
  /// **'Example sentence (optional)'**
  String get exampleSentence;

  /// No description provided for @noteLabel.
  ///
  /// In en, this message translates to:
  /// **'Note'**
  String get noteLabel;

  /// No description provided for @confirmDelete.
  ///
  /// In en, this message translates to:
  /// **'Are you sure you want to delete this?'**
  String get confirmDelete;

  /// No description provided for @flipCard.
  ///
  /// In en, this message translates to:
  /// **'Tap to flip'**
  String get flipCard;

  /// No description provided for @showAnswer.
  ///
  /// In en, this message translates to:
  /// **'Show Answer'**
  String get showAnswer;

  /// No description provided for @nextCard.
  ///
  /// In en, this message translates to:
  /// **'Next Card'**
  String get nextCard;

  /// No description provided for @previousCard.
  ///
  /// In en, this message translates to:
  /// **'Previous Card'**
  String get previousCard;

  /// No description provided for @finishStudy.
  ///
  /// In en, this message translates to:
  /// **'Finish Study'**
  String get finishStudy;

  /// No description provided for @studyComplete.
  ///
  /// In en, this message translates to:
  /// **'Study Complete!'**
  String get studyComplete;

  /// No description provided for @cardsReviewed.
  ///
  /// In en, this message translates to:
  /// **'Cards Reviewed'**
  String get cardsReviewed;

  /// No description provided for @today.
  ///
  /// In en, this message translates to:
  /// **'Today'**
  String get today;

  /// No description provided for @thisWeek.
  ///
  /// In en, this message translates to:
  /// **'This Week'**
  String get thisWeek;

  /// No description provided for @thisMonth.
  ///
  /// In en, this message translates to:
  /// **'This Month'**
  String get thisMonth;

  /// No description provided for @allTime.
  ///
  /// In en, this message translates to:
  /// **'All Time'**
  String get allTime;

  /// No description provided for @library.
  ///
  /// In en, this message translates to:
  /// **'Library'**
  String get library;

  /// No description provided for @dictionary.
  ///
  /// In en, this message translates to:
  /// **'Dictionary'**
  String get dictionary;

  /// No description provided for @stats.
  ///
  /// In en, this message translates to:
  /// **'Stats'**
  String get stats;

  /// No description provided for @featured.
  ///
  /// In en, this message translates to:
  /// **'Featured'**
  String get featured;

  /// No description provided for @topRated.
  ///
  /// In en, this message translates to:
  /// **'Top Rated'**
  String get topRated;

  /// No description provided for @newDecks.
  ///
  /// In en, this message translates to:
  /// **'New'**
  String get newDecks;

  /// No description provided for @browse.
  ///
  /// In en, this message translates to:
  /// **'Browse'**
  String get browse;

  /// No description provided for @goodMorning.
  ///
  /// In en, this message translates to:
  /// **'Good morning!'**
  String get goodMorning;

  /// No description provided for @goodAfternoon.
  ///
  /// In en, this message translates to:
  /// **'Good afternoon!'**
  String get goodAfternoon;

  /// No description provided for @goodEvening.
  ///
  /// In en, this message translates to:
  /// **'Good evening!'**
  String get goodEvening;

  /// No description provided for @readyToLearn.
  ///
  /// In en, this message translates to:
  /// **'Ready to learn some new words?'**
  String get readyToLearn;

  /// No description provided for @allCaughtUp.
  ///
  /// In en, this message translates to:
  /// **'All caught up!'**
  String get allCaughtUp;

  /// No description provided for @noCardsToReviewToday.
  ///
  /// In en, this message translates to:
  /// **'No cards to review today'**
  String get noCardsToReviewToday;

  /// No description provided for @due.
  ///
  /// In en, this message translates to:
  /// **'Due'**
  String get due;

  /// No description provided for @dueToday.
  ///
  /// In en, this message translates to:
  /// **'Due Today'**
  String get dueToday;

  /// No description provided for @recentDecks.
  ///
  /// In en, this message translates to:
  /// **'Recent Decks'**
  String get recentDecks;

  /// No description provided for @dayStreak.
  ///
  /// In en, this message translates to:
  /// **'{count} day streak'**
  String dayStreak(int count);

  /// No description provided for @cardsDue.
  ///
  /// In en, this message translates to:
  /// **'{count} cards due'**
  String cardsDue(int count);

  /// No description provided for @cards.
  ///
  /// In en, this message translates to:
  /// **'Cards'**
  String get cards;

  /// No description provided for @myDecks.
  ///
  /// In en, this message translates to:
  /// **'My Decks'**
  String get myDecks;

  /// No description provided for @noDecksYet.
  ///
  /// In en, this message translates to:
  /// **'No decks yet'**
  String get noDecksYet;

  /// No description provided for @createFirstDeck.
  ///
  /// In en, this message translates to:
  /// **'Create your first deck to start learning!'**
  String get createFirstDeck;

  /// No description provided for @edit.
  ///
  /// In en, this message translates to:
  /// **'Edit'**
  String get edit;

  /// No description provided for @export.
  ///
  /// In en, this message translates to:
  /// **'Export'**
  String get export;

  /// No description provided for @importCards.
  ///
  /// In en, this message translates to:
  /// **'Import Cards'**
  String get importCards;

  /// No description provided for @publishToLibrary.
  ///
  /// In en, this message translates to:
  /// **'Publish to Library'**
  String get publishToLibrary;

  /// No description provided for @displayNameRequired.
  ///
  /// In en, this message translates to:
  /// **'Please set your display name before publishing'**
  String get displayNameRequired;

  /// No description provided for @displayNameHint.
  ///
  /// In en, this message translates to:
  /// **'Enter your display name'**
  String get displayNameHint;

  /// No description provided for @setDisplayName.
  ///
  /// In en, this message translates to:
  /// **'Set Display Name'**
  String get setDisplayName;

  /// No description provided for @unlinkFromLibrary.
  ///
  /// In en, this message translates to:
  /// **'Unlink from Library'**
  String get unlinkFromLibrary;

  /// No description provided for @managePublished.
  ///
  /// In en, this message translates to:
  /// **'Manage Published'**
  String get managePublished;

  /// No description provided for @loadingDecks.
  ///
  /// In en, this message translates to:
  /// **'Loading decks...'**
  String get loadingDecks;

  /// No description provided for @total.
  ///
  /// In en, this message translates to:
  /// **'Total'**
  String get total;

  /// No description provided for @newCards.
  ///
  /// In en, this message translates to:
  /// **'New'**
  String get newCards;

  /// No description provided for @learning.
  ///
  /// In en, this message translates to:
  /// **'Learning'**
  String get learning;

  /// No description provided for @reviewCards.
  ///
  /// In en, this message translates to:
  /// **'Review'**
  String get reviewCards;

  /// No description provided for @published.
  ///
  /// In en, this message translates to:
  /// **'Published'**
  String get published;

  /// No description provided for @nCards.
  ///
  /// In en, this message translates to:
  /// **'{count} cards'**
  String nCards(int count);

  /// No description provided for @nNew.
  ///
  /// In en, this message translates to:
  /// **'{count} new'**
  String nNew(int count);

  /// No description provided for @nReview.
  ///
  /// In en, this message translates to:
  /// **'{count} review'**
  String nReview(int count);

  /// No description provided for @skip.
  ///
  /// In en, this message translates to:
  /// **'Skip'**
  String get skip;

  /// No description provided for @shuffle.
  ///
  /// In en, this message translates to:
  /// **'Shuffle'**
  String get shuffle;

  /// No description provided for @tryAgain.
  ///
  /// In en, this message translates to:
  /// **'Try again'**
  String get tryAgain;

  /// No description provided for @anError.
  ///
  /// In en, this message translates to:
  /// **'An error occurred'**
  String get anError;

  /// No description provided for @cardsStudied.
  ///
  /// In en, this message translates to:
  /// **'Cards Studied'**
  String get cardsStudied;

  /// No description provided for @time.
  ///
  /// In en, this message translates to:
  /// **'Time'**
  String get time;

  /// No description provided for @done.
  ///
  /// In en, this message translates to:
  /// **'Done'**
  String get done;

  /// No description provided for @studyAgain.
  ///
  /// In en, this message translates to:
  /// **'Study Again'**
  String get studyAgain;

  /// No description provided for @endSession.
  ///
  /// In en, this message translates to:
  /// **'End Session'**
  String get endSession;

  /// No description provided for @continueSession.
  ///
  /// In en, this message translates to:
  /// **'Continue'**
  String get continueSession;

  /// No description provided for @progressSaved.
  ///
  /// In en, this message translates to:
  /// **'Your progress will be saved.'**
  String get progressSaved;

  /// No description provided for @studyN.
  ///
  /// In en, this message translates to:
  /// **'Study ({count})'**
  String studyN(int count);

  /// No description provided for @wordFront.
  ///
  /// In en, this message translates to:
  /// **'Word / Front'**
  String get wordFront;

  /// No description provided for @enterWord.
  ///
  /// In en, this message translates to:
  /// **'Enter the word to learn'**
  String get enterWord;

  /// No description provided for @lookUp.
  ///
  /// In en, this message translates to:
  /// **'Look up'**
  String get lookUp;

  /// No description provided for @phoneticReading.
  ///
  /// In en, this message translates to:
  /// **'Phonetic / Reading (optional)'**
  String get phoneticReading;

  /// No description provided for @phoneticHint.
  ///
  /// In en, this message translates to:
  /// **'IPA, Pinyin, Hiragana, etc.'**
  String get phoneticHint;

  /// No description provided for @meaningBack.
  ///
  /// In en, this message translates to:
  /// **'Meaning / Back'**
  String get meaningBack;

  /// No description provided for @enterMeaning.
  ///
  /// In en, this message translates to:
  /// **'Enter the meaning in Vietnamese'**
  String get enterMeaning;

  /// No description provided for @addExample.
  ///
  /// In en, this message translates to:
  /// **'Add an example sentence'**
  String get addExample;

  /// No description provided for @notesOptional.
  ///
  /// In en, this message translates to:
  /// **'Notes (optional)'**
  String get notesOptional;

  /// No description provided for @addNotes.
  ///
  /// In en, this message translates to:
  /// **'Add any notes or hints'**
  String get addNotes;

  /// No description provided for @tagsOptional.
  ///
  /// In en, this message translates to:
  /// **'Tags (optional)'**
  String get tagsOptional;

  /// No description provided for @tagsHint.
  ///
  /// In en, this message translates to:
  /// **'verb, N5, food (comma-separated)'**
  String get tagsHint;

  /// No description provided for @update.
  ///
  /// In en, this message translates to:
  /// **'Update'**
  String get update;

  /// No description provided for @addFlashcard.
  ///
  /// In en, this message translates to:
  /// **'Add Flashcard'**
  String get addFlashcard;

  /// No description provided for @addAndCreateAnother.
  ///
  /// In en, this message translates to:
  /// **'Add & Create Another'**
  String get addAndCreateAnother;

  /// No description provided for @autoFilled.
  ///
  /// In en, this message translates to:
  /// **'Auto-filled from dictionary'**
  String get autoFilled;

  /// No description provided for @wordNotFound.
  ///
  /// In en, this message translates to:
  /// **'Word not found'**
  String get wordNotFound;

  /// No description provided for @pleaseEnterWord.
  ///
  /// In en, this message translates to:
  /// **'Please enter a word'**
  String get pleaseEnterWord;

  /// No description provided for @pleaseEnterMeaning.
  ///
  /// In en, this message translates to:
  /// **'Please enter the meaning'**
  String get pleaseEnterMeaning;

  /// No description provided for @pleaseEnterWordFirst.
  ///
  /// In en, this message translates to:
  /// **'Please enter a word first'**
  String get pleaseEnterWordFirst;

  /// No description provided for @flashcardAdded.
  ///
  /// In en, this message translates to:
  /// **'Flashcard added!'**
  String get flashcardAdded;

  /// No description provided for @autoFillFromDictionary.
  ///
  /// In en, this message translates to:
  /// **'Auto-fill from dictionary'**
  String get autoFillFromDictionary;

  /// No description provided for @viewCards.
  ///
  /// In en, this message translates to:
  /// **'View Cards'**
  String get viewCards;

  /// No description provided for @noFlashcards.
  ///
  /// In en, this message translates to:
  /// **'No flashcards'**
  String get noFlashcards;

  /// No description provided for @sourceLanguageLabel.
  ///
  /// In en, this message translates to:
  /// **'Source Language:'**
  String get sourceLanguageLabel;

  /// No description provided for @searchForWord.
  ///
  /// In en, this message translates to:
  /// **'Search for a word...'**
  String get searchForWord;

  /// No description provided for @lookingUp.
  ///
  /// In en, this message translates to:
  /// **'Looking up...'**
  String get lookingUp;

  /// No description provided for @enterWordToLookUp.
  ///
  /// In en, this message translates to:
  /// **'Enter a word to look up'**
  String get enterWordToLookUp;

  /// No description provided for @addToDeck.
  ///
  /// In en, this message translates to:
  /// **'Add to Deck'**
  String get addToDeck;

  /// No description provided for @synonyms.
  ///
  /// In en, this message translates to:
  /// **'Synonyms'**
  String get synonyms;

  /// No description provided for @antonyms.
  ///
  /// In en, this message translates to:
  /// **'Antonyms'**
  String get antonyms;

  /// No description provided for @resultLimit.
  ///
  /// In en, this message translates to:
  /// **'Result Limit'**
  String get resultLimit;

  /// No description provided for @dictionarySettings.
  ///
  /// In en, this message translates to:
  /// **'Dictionary'**
  String get dictionarySettings;

  /// No description provided for @filterMode.
  ///
  /// In en, this message translates to:
  /// **'Filter Mode'**
  String get filterMode;

  /// No description provided for @filterExactFirst.
  ///
  /// In en, this message translates to:
  /// **'Exact match first'**
  String get filterExactFirst;

  /// No description provided for @filterExactFirstDesc.
  ///
  /// In en, this message translates to:
  /// **'Prioritize exact match, then results with meanings'**
  String get filterExactFirstDesc;

  /// No description provided for @filterWithMeanings.
  ///
  /// In en, this message translates to:
  /// **'With meanings only'**
  String get filterWithMeanings;

  /// No description provided for @filterWithMeaningsDesc.
  ///
  /// In en, this message translates to:
  /// **'Only show results that have definitions'**
  String get filterWithMeaningsDesc;

  /// No description provided for @filterAll.
  ///
  /// In en, this message translates to:
  /// **'Show all'**
  String get filterAll;

  /// No description provided for @filterAllDesc.
  ///
  /// In en, this message translates to:
  /// **'Show all results without filtering'**
  String get filterAllDesc;

  /// No description provided for @fallbackToEnglish.
  ///
  /// In en, this message translates to:
  /// **'Fallback to English'**
  String get fallbackToEnglish;

  /// No description provided for @fallbackToEnglishDesc.
  ///
  /// In en, this message translates to:
  /// **'Use English dictionary if Vietnamese not found'**
  String get fallbackToEnglishDesc;

  /// No description provided for @selectDeck.
  ///
  /// In en, this message translates to:
  /// **'Select Deck'**
  String get selectDeck;

  /// No description provided for @addedToDeck.
  ///
  /// In en, this message translates to:
  /// **'Added to deck'**
  String get addedToDeck;

  /// No description provided for @appearance.
  ///
  /// In en, this message translates to:
  /// **'Appearance'**
  String get appearance;

  /// Deck click action setting title
  ///
  /// In en, this message translates to:
  /// **'Deck tap action'**
  String get deckClickAction;

  /// No description provided for @deckClickActionSubtitle.
  ///
  /// In en, this message translates to:
  /// **'Default action when tapping a deck'**
  String get deckClickActionSubtitle;

  /// No description provided for @deckClickActionDetail.
  ///
  /// In en, this message translates to:
  /// **'View Details'**
  String get deckClickActionDetail;

  /// No description provided for @deckClickActionBrowse.
  ///
  /// In en, this message translates to:
  /// **'Browse Cards'**
  String get deckClickActionBrowse;

  /// No description provided for @useDarkTheme.
  ///
  /// In en, this message translates to:
  /// **'Use dark theme'**
  String get useDarkTheme;

  /// No description provided for @studySettings.
  ///
  /// In en, this message translates to:
  /// **'Study'**
  String get studySettings;

  /// No description provided for @newCardsPerDay.
  ///
  /// In en, this message translates to:
  /// **'New cards per day'**
  String get newCardsPerDay;

  /// No description provided for @reviewCardsPerDay.
  ///
  /// In en, this message translates to:
  /// **'Review cards per day'**
  String get reviewCardsPerDay;

  /// No description provided for @showPhonetic.
  ///
  /// In en, this message translates to:
  /// **'Show phonetic'**
  String get showPhonetic;

  /// No description provided for @displayPronunciation.
  ///
  /// In en, this message translates to:
  /// **'Display pronunciation on cards'**
  String get displayPronunciation;

  /// No description provided for @autoPlayAudio.
  ///
  /// In en, this message translates to:
  /// **'Auto-play audio'**
  String get autoPlayAudio;

  /// No description provided for @automaticallyPlayPronunciation.
  ///
  /// In en, this message translates to:
  /// **'Automatically play pronunciation'**
  String get automaticallyPlayPronunciation;

  /// No description provided for @backupSync.
  ///
  /// In en, this message translates to:
  /// **'Backup & Sync'**
  String get backupSync;

  /// No description provided for @backupToCloud.
  ///
  /// In en, this message translates to:
  /// **'Backup to Cloud'**
  String get backupToCloud;

  /// No description provided for @saveDataToCloud.
  ///
  /// In en, this message translates to:
  /// **'Save your data to the cloud'**
  String get saveDataToCloud;

  /// No description provided for @restoreFromCloud.
  ///
  /// In en, this message translates to:
  /// **'Restore from Cloud'**
  String get restoreFromCloud;

  /// No description provided for @restoreDataFromCloud.
  ///
  /// In en, this message translates to:
  /// **'Restore your data from the cloud'**
  String get restoreDataFromCloud;

  /// No description provided for @firebaseNotConfigured.
  ///
  /// In en, this message translates to:
  /// **'Firebase not configured'**
  String get firebaseNotConfigured;

  /// No description provided for @autoSync.
  ///
  /// In en, this message translates to:
  /// **'Auto-sync'**
  String get autoSync;

  /// No description provided for @autoSyncWhenOnline.
  ///
  /// In en, this message translates to:
  /// **'Automatically sync when online'**
  String get autoSyncWhenOnline;

  /// No description provided for @importExport.
  ///
  /// In en, this message translates to:
  /// **'Import & Export'**
  String get importExport;

  /// No description provided for @importFromJson.
  ///
  /// In en, this message translates to:
  /// **'Import from JSON file'**
  String get importFromJson;

  /// No description provided for @exportAllDecks.
  ///
  /// In en, this message translates to:
  /// **'Export All Decks'**
  String get exportAllDecks;

  /// No description provided for @exportToJson.
  ///
  /// In en, this message translates to:
  /// **'Export to JSON file'**
  String get exportToJson;

  /// No description provided for @about.
  ///
  /// In en, this message translates to:
  /// **'About'**
  String get about;

  /// No description provided for @version.
  ///
  /// In en, this message translates to:
  /// **'Version'**
  String get version;

  /// No description provided for @sendFeedback.
  ///
  /// In en, this message translates to:
  /// **'Send Feedback'**
  String get sendFeedback;

  /// No description provided for @rateApp.
  ///
  /// In en, this message translates to:
  /// **'Rate App'**
  String get rateApp;

  /// No description provided for @dangerZone.
  ///
  /// In en, this message translates to:
  /// **'Danger Zone'**
  String get dangerZone;

  /// No description provided for @resetAllData.
  ///
  /// In en, this message translates to:
  /// **'Reset All Data'**
  String get resetAllData;

  /// No description provided for @deleteAllData.
  ///
  /// In en, this message translates to:
  /// **'Delete all decks and cards'**
  String get deleteAllData;

  /// No description provided for @resetConfirmTitle.
  ///
  /// In en, this message translates to:
  /// **'Reset All Data?'**
  String get resetConfirmTitle;

  /// No description provided for @resetConfirmMessage.
  ///
  /// In en, this message translates to:
  /// **'This will permanently delete all your decks, flashcards, and study progress. This action cannot be undone.'**
  String get resetConfirmMessage;

  /// No description provided for @reset.
  ///
  /// In en, this message translates to:
  /// **'Reset'**
  String get reset;

  /// No description provided for @dataReset.
  ///
  /// In en, this message translates to:
  /// **'All data has been reset'**
  String get dataReset;

  /// No description provided for @selectLanguage.
  ///
  /// In en, this message translates to:
  /// **'Select Language'**
  String get selectLanguage;

  /// No description provided for @numberOfCards.
  ///
  /// In en, this message translates to:
  /// **'Number of cards'**
  String get numberOfCards;

  /// No description provided for @overview.
  ///
  /// In en, this message translates to:
  /// **'Overview'**
  String get overview;

  /// No description provided for @days.
  ///
  /// In en, this message translates to:
  /// **'days'**
  String get days;

  /// No description provided for @created.
  ///
  /// In en, this message translates to:
  /// **'created'**
  String get created;

  /// No description provided for @weeklyActivity.
  ///
  /// In en, this message translates to:
  /// **'Weekly Activity'**
  String get weeklyActivity;

  /// No description provided for @studyHeatmap.
  ///
  /// In en, this message translates to:
  /// **'Study Heatmap'**
  String get studyHeatmap;

  /// No description provided for @cardMastery.
  ///
  /// In en, this message translates to:
  /// **'Card Mastery'**
  String get cardMastery;

  /// No description provided for @learningCards.
  ///
  /// In en, this message translates to:
  /// **'Learning'**
  String get learningCards;

  /// No description provided for @matureCards.
  ///
  /// In en, this message translates to:
  /// **'Mature'**
  String get matureCards;

  /// No description provided for @deckProgress.
  ///
  /// In en, this message translates to:
  /// **'Deck Progress'**
  String get deckProgress;

  /// No description provided for @cardsLearnedCount.
  ///
  /// In en, this message translates to:
  /// **'{learned} / {total} cards learned'**
  String cardsLearnedCount(int learned, int total);

  /// No description provided for @dueCount.
  ///
  /// In en, this message translates to:
  /// **'{count} due'**
  String dueCount(int count);

  /// No description provided for @mon.
  ///
  /// In en, this message translates to:
  /// **'Mon'**
  String get mon;

  /// No description provided for @tue.
  ///
  /// In en, this message translates to:
  /// **'Tue'**
  String get tue;

  /// No description provided for @wed.
  ///
  /// In en, this message translates to:
  /// **'Wed'**
  String get wed;

  /// No description provided for @thu.
  ///
  /// In en, this message translates to:
  /// **'Thu'**
  String get thu;

  /// No description provided for @fri.
  ///
  /// In en, this message translates to:
  /// **'Fri'**
  String get fri;

  /// No description provided for @sat.
  ///
  /// In en, this message translates to:
  /// **'Sat'**
  String get sat;

  /// No description provided for @sun.
  ///
  /// In en, this message translates to:
  /// **'Sun'**
  String get sun;

  /// No description provided for @filter.
  ///
  /// In en, this message translates to:
  /// **'Filter'**
  String get filter;

  /// No description provided for @all.
  ///
  /// In en, this message translates to:
  /// **'All'**
  String get all;

  /// No description provided for @noFeaturedDecks.
  ///
  /// In en, this message translates to:
  /// **'No featured decks yet'**
  String get noFeaturedDecks;

  /// No description provided for @noRatedDecks.
  ///
  /// In en, this message translates to:
  /// **'No rated decks yet'**
  String get noRatedDecks;

  /// No description provided for @noDecksYetSimple.
  ///
  /// In en, this message translates to:
  /// **'No decks yet'**
  String get noDecksYetSimple;

  /// No description provided for @noDecksFound.
  ///
  /// In en, this message translates to:
  /// **'No decks found'**
  String get noDecksFound;

  /// No description provided for @unableToConnect.
  ///
  /// In en, this message translates to:
  /// **'Unable to connect to library'**
  String get unableToConnect;

  /// No description provided for @retry.
  ///
  /// In en, this message translates to:
  /// **'Retry'**
  String get retry;

  /// No description provided for @searchDecks.
  ///
  /// In en, this message translates to:
  /// **'Search by name or tag...'**
  String get searchDecks;

  /// No description provided for @popularSearches.
  ///
  /// In en, this message translates to:
  /// **'Popular Searches'**
  String get popularSearches;

  /// No description provided for @browseByCategory.
  ///
  /// In en, this message translates to:
  /// **'Browse by Category'**
  String get browseByCategory;

  /// No description provided for @noResultsFor.
  ///
  /// In en, this message translates to:
  /// **'No results for \"{query}\"'**
  String noResultsFor(String query);

  /// No description provided for @tryDifferentKeywords.
  ///
  /// In en, this message translates to:
  /// **'Try different keywords or browse categories'**
  String get tryDifferentKeywords;

  /// No description provided for @decksCount.
  ///
  /// In en, this message translates to:
  /// **'{count} decks'**
  String decksCount(int count);

  /// No description provided for @resultsFor.
  ///
  /// In en, this message translates to:
  /// **'{count} results for \"{query}\"'**
  String resultsFor(int count, String query);

  /// No description provided for @deckDetails.
  ///
  /// In en, this message translates to:
  /// **'Deck Details'**
  String get deckDetails;

  /// No description provided for @ratingsReviews.
  ///
  /// In en, this message translates to:
  /// **'Ratings & Reviews'**
  String get ratingsReviews;

  /// No description provided for @previewCards.
  ///
  /// In en, this message translates to:
  /// **'Preview Cards'**
  String get previewCards;

  /// No description provided for @editReview.
  ///
  /// In en, this message translates to:
  /// **'Edit Review'**
  String get editReview;

  /// No description provided for @rate.
  ///
  /// In en, this message translates to:
  /// **'Rate'**
  String get rate;

  /// No description provided for @signInToRate.
  ///
  /// In en, this message translates to:
  /// **'Sign in to rate this deck'**
  String get signInToRate;

  /// No description provided for @yourRating.
  ///
  /// In en, this message translates to:
  /// **'Your rating: '**
  String get yourRating;

  /// No description provided for @anonymous.
  ///
  /// In en, this message translates to:
  /// **'Anonymous'**
  String get anonymous;

  /// No description provided for @noCardsPreview.
  ///
  /// In en, this message translates to:
  /// **'No cards to preview'**
  String get noCardsPreview;

  /// No description provided for @alreadyImported.
  ///
  /// In en, this message translates to:
  /// **'Already Imported'**
  String get alreadyImported;

  /// No description provided for @failedToLoad.
  ///
  /// In en, this message translates to:
  /// **'Failed to load deck'**
  String get failedToLoad;

  /// No description provided for @shareComingSoon.
  ///
  /// In en, this message translates to:
  /// **'Share feature coming soon'**
  String get shareComingSoon;

  /// No description provided for @successfullyImported.
  ///
  /// In en, this message translates to:
  /// **'Successfully imported \"{name}\"'**
  String successfullyImported(String name);

  /// No description provided for @view.
  ///
  /// In en, this message translates to:
  /// **'View'**
  String get view;

  /// No description provided for @failedToImport.
  ///
  /// In en, this message translates to:
  /// **'Failed to import: {error}'**
  String failedToImport(String error);

  /// No description provided for @downloadsCount.
  ///
  /// In en, this message translates to:
  /// **'{count} downloads'**
  String downloadsCount(int count);

  /// No description provided for @reviewsCount.
  ///
  /// In en, this message translates to:
  /// **'{count} reviews'**
  String reviewsCount(int count);

  /// No description provided for @cardsCount.
  ///
  /// In en, this message translates to:
  /// **'{count} cards'**
  String cardsCount(int count);

  /// No description provided for @publishDeck.
  ///
  /// In en, this message translates to:
  /// **'Publish Deck'**
  String get publishDeck;

  /// No description provided for @deckNotFound.
  ///
  /// In en, this message translates to:
  /// **'Deck not found'**
  String get deckNotFound;

  /// No description provided for @category.
  ///
  /// In en, this message translates to:
  /// **'Category'**
  String get category;

  /// No description provided for @selectCategory.
  ///
  /// In en, this message translates to:
  /// **'Select a category'**
  String get selectCategory;

  /// No description provided for @pleaseSelectCategory.
  ///
  /// In en, this message translates to:
  /// **'Please select a category'**
  String get pleaseSelectCategory;

  /// No description provided for @addTagsHelp.
  ///
  /// In en, this message translates to:
  /// **'Add tags to help users find your deck'**
  String get addTagsHelp;

  /// No description provided for @publishingGuidelines.
  ///
  /// In en, this message translates to:
  /// **'Publishing Guidelines'**
  String get publishingGuidelines;

  /// No description provided for @qualityContent.
  ///
  /// In en, this message translates to:
  /// **'Make sure your deck has quality content'**
  String get qualityContent;

  /// No description provided for @appropriateCategories.
  ///
  /// In en, this message translates to:
  /// **'Use appropriate categories and tags'**
  String get appropriateCategories;

  /// No description provided for @avoidCopyrighted.
  ///
  /// In en, this message translates to:
  /// **'Avoid copyrighted material'**
  String get avoidCopyrighted;

  /// No description provided for @canUpdateAnytime.
  ///
  /// In en, this message translates to:
  /// **'You can update or unpublish anytime'**
  String get canUpdateAnytime;

  /// No description provided for @deckPublished.
  ///
  /// In en, this message translates to:
  /// **'Deck published successfully!'**
  String get deckPublished;

  /// No description provided for @deckUpdated.
  ///
  /// In en, this message translates to:
  /// **'Deck updated successfully!'**
  String get deckUpdated;

  /// No description provided for @myPublishedDecks.
  ///
  /// In en, this message translates to:
  /// **'My Published Decks'**
  String get myPublishedDecks;

  /// No description provided for @active.
  ///
  /// In en, this message translates to:
  /// **'Active'**
  String get active;

  /// No description provided for @inactive.
  ///
  /// In en, this message translates to:
  /// **'Inactive'**
  String get inactive;

  /// No description provided for @noPublishedDecks.
  ///
  /// In en, this message translates to:
  /// **'No Published Decks'**
  String get noPublishedDecks;

  /// No description provided for @shareWithCommunity.
  ///
  /// In en, this message translates to:
  /// **'Share your decks with the community'**
  String get shareWithCommunity;

  /// No description provided for @pushUpdate.
  ///
  /// In en, this message translates to:
  /// **'Push Update'**
  String get pushUpdate;

  /// No description provided for @syncChanges.
  ///
  /// In en, this message translates to:
  /// **'Sync changes from local deck'**
  String get syncChanges;

  /// No description provided for @unpublish.
  ///
  /// In en, this message translates to:
  /// **'Unpublish'**
  String get unpublish;

  /// No description provided for @removeFromLibrary.
  ///
  /// In en, this message translates to:
  /// **'Remove from public library'**
  String get removeFromLibrary;

  /// No description provided for @viewAnalytics.
  ///
  /// In en, this message translates to:
  /// **'View Analytics'**
  String get viewAnalytics;

  /// No description provided for @analyticsComingSoon.
  ///
  /// In en, this message translates to:
  /// **'Analytics coming soon'**
  String get analyticsComingSoon;

  /// No description provided for @updatingDeck.
  ///
  /// In en, this message translates to:
  /// **'Updating published deck...'**
  String get updatingDeck;

  /// No description provided for @unpublishConfirm.
  ///
  /// In en, this message translates to:
  /// **'Unpublish Deck?'**
  String get unpublishConfirm;

  /// No description provided for @unpublishDescription.
  ///
  /// In en, this message translates to:
  /// **'This will remove the deck from the public library. Users who already imported it will still have their copies.'**
  String get unpublishDescription;

  /// No description provided for @deckUnpublished.
  ///
  /// In en, this message translates to:
  /// **'Deck unpublished'**
  String get deckUnpublished;

  /// No description provided for @updates.
  ///
  /// In en, this message translates to:
  /// **'Updates'**
  String get updates;

  /// No description provided for @markAllRead.
  ///
  /// In en, this message translates to:
  /// **'Mark all read'**
  String get markAllRead;

  /// No description provided for @availableUpdates.
  ///
  /// In en, this message translates to:
  /// **'Available Updates'**
  String get availableUpdates;

  /// No description provided for @decksHaveUpdates.
  ///
  /// In en, this message translates to:
  /// **'{count} decks have updates'**
  String decksHaveUpdates(int count);

  /// No description provided for @syncAll.
  ///
  /// In en, this message translates to:
  /// **'Sync All'**
  String get syncAll;

  /// No description provided for @sync.
  ///
  /// In en, this message translates to:
  /// **'Sync'**
  String get sync;

  /// No description provided for @history.
  ///
  /// In en, this message translates to:
  /// **'History'**
  String get history;

  /// No description provided for @updatedToVersion.
  ///
  /// In en, this message translates to:
  /// **'Updated to v{version}'**
  String updatedToVersion(int version);

  /// No description provided for @checkForUpdates.
  ///
  /// In en, this message translates to:
  /// **'Check for Updates'**
  String get checkForUpdates;

  /// No description provided for @noUpdatesAvailable.
  ///
  /// In en, this message translates to:
  /// **'No updates available'**
  String get noUpdatesAvailable;

  /// No description provided for @loading.
  ///
  /// In en, this message translates to:
  /// **'Loading...'**
  String get loading;

  /// No description provided for @error.
  ///
  /// In en, this message translates to:
  /// **'Error'**
  String get error;

  /// No description provided for @success.
  ///
  /// In en, this message translates to:
  /// **'Success'**
  String get success;

  /// No description provided for @confirm.
  ///
  /// In en, this message translates to:
  /// **'Confirm'**
  String get confirm;

  /// No description provided for @deleteConfirmTitle.
  ///
  /// In en, this message translates to:
  /// **'Delete {name}'**
  String deleteConfirmTitle(String name);

  /// No description provided for @deleteConfirmMessage.
  ///
  /// In en, this message translates to:
  /// **'Are you sure you want to delete \"{name}\"? This action cannot be undone.'**
  String deleteConfirmMessage(String name);

  /// No description provided for @actionCannotBeUndone.
  ///
  /// In en, this message translates to:
  /// **'This action cannot be undone.'**
  String get actionCannotBeUndone;

  /// No description provided for @unlinkDeck.
  ///
  /// In en, this message translates to:
  /// **'Unlink Deck'**
  String get unlinkDeck;

  /// No description provided for @unlinkDeckMessage.
  ///
  /// In en, this message translates to:
  /// **'This will remove the connection to the original deck. You will no longer receive updates from the author.'**
  String get unlinkDeckMessage;

  /// No description provided for @unlink.
  ///
  /// In en, this message translates to:
  /// **'Unlink'**
  String get unlink;

  /// No description provided for @deckUnlinked.
  ///
  /// In en, this message translates to:
  /// **'Deck unlinked'**
  String get deckUnlinked;

  /// No description provided for @noFlashcardsYet.
  ///
  /// In en, this message translates to:
  /// **'No flashcards yet'**
  String get noFlashcardsYet;

  /// No description provided for @addFlashcardsToStart.
  ///
  /// In en, this message translates to:
  /// **'Add flashcards to start learning!'**
  String get addFlashcardsToStart;

  /// No description provided for @descriptionOptional.
  ///
  /// In en, this message translates to:
  /// **'Description (optional)'**
  String get descriptionOptional;

  /// No description provided for @describeWhatDeckAbout.
  ///
  /// In en, this message translates to:
  /// **'Describe what this deck is about'**
  String get describeWhatDeckAbout;

  /// No description provided for @pleaseEnterDeckName.
  ///
  /// In en, this message translates to:
  /// **'Please enter a deck name'**
  String get pleaseEnterDeckName;

  /// No description provided for @deckNameHint.
  ///
  /// In en, this message translates to:
  /// **'e.g., Japanese N5 Vocabulary'**
  String get deckNameHint;

  /// No description provided for @languageOfWordsToLearn.
  ///
  /// In en, this message translates to:
  /// **'The language of the words you want to learn'**
  String get languageOfWordsToLearn;

  /// No description provided for @updateDeck.
  ///
  /// In en, this message translates to:
  /// **'Update Deck'**
  String get updateDeck;

  /// No description provided for @image.
  ///
  /// In en, this message translates to:
  /// **'Image'**
  String get image;

  /// No description provided for @imageOptional.
  ///
  /// In en, this message translates to:
  /// **'Image (optional)'**
  String get imageOptional;

  /// No description provided for @localFile.
  ///
  /// In en, this message translates to:
  /// **'Local File'**
  String get localFile;

  /// No description provided for @imageUrl.
  ///
  /// In en, this message translates to:
  /// **'Image URL'**
  String get imageUrl;

  /// No description provided for @enterImageUrl.
  ///
  /// In en, this message translates to:
  /// **'Enter image URL'**
  String get enterImageUrl;

  /// No description provided for @invalidImageUrl.
  ///
  /// In en, this message translates to:
  /// **'Invalid image URL'**
  String get invalidImageUrl;

  /// No description provided for @tapToAddImage.
  ///
  /// In en, this message translates to:
  /// **'Tap to add image'**
  String get tapToAddImage;

  /// No description provided for @changeImage.
  ///
  /// In en, this message translates to:
  /// **'Change image'**
  String get changeImage;

  /// No description provided for @removeImage.
  ///
  /// In en, this message translates to:
  /// **'Remove image'**
  String get removeImage;

  /// No description provided for @uploadImage.
  ///
  /// In en, this message translates to:
  /// **'Upload image'**
  String get uploadImage;

  /// No description provided for @frontImage.
  ///
  /// In en, this message translates to:
  /// **'Front Image'**
  String get frontImage;

  /// No description provided for @backImage.
  ///
  /// In en, this message translates to:
  /// **'Back Image'**
  String get backImage;

  /// No description provided for @shareImageOnBothSides.
  ///
  /// In en, this message translates to:
  /// **'Share image on both sides'**
  String get shareImageOnBothSides;

  /// No description provided for @shareImageDescription.
  ///
  /// In en, this message translates to:
  /// **'Show the front image on the back side as well'**
  String get shareImageDescription;

  /// No description provided for @flashcardImageSize.
  ///
  /// In en, this message translates to:
  /// **'Flashcard Image Size'**
  String get flashcardImageSize;

  /// No description provided for @recommendedForMobile.
  ///
  /// In en, this message translates to:
  /// **'Recommended for mobile'**
  String get recommendedForMobile;

  /// No description provided for @recommendedForDesktop.
  ///
  /// In en, this message translates to:
  /// **'Recommended for desktop'**
  String get recommendedForDesktop;

  /// No description provided for @balanced.
  ///
  /// In en, this message translates to:
  /// **'Balanced'**
  String get balanced;

  /// No description provided for @flashcardFontSize.
  ///
  /// In en, this message translates to:
  /// **'Flashcard Font Size'**
  String get flashcardFontSize;

  /// No description provided for @mainTextSize.
  ///
  /// In en, this message translates to:
  /// **'Main Text'**
  String get mainTextSize;

  /// No description provided for @phoneticTextSize.
  ///
  /// In en, this message translates to:
  /// **'Phonetic Text'**
  String get phoneticTextSize;

  /// No description provided for @detailTextSize.
  ///
  /// In en, this message translates to:
  /// **'Example & Note'**
  String get detailTextSize;

  /// No description provided for @fontSizePixels.
  ///
  /// In en, this message translates to:
  /// **'{size}px'**
  String fontSizePixels(int size);

  /// No description provided for @small.
  ///
  /// In en, this message translates to:
  /// **'Small'**
  String get small;

  /// No description provided for @medium.
  ///
  /// In en, this message translates to:
  /// **'Medium'**
  String get medium;

  /// No description provided for @large.
  ///
  /// In en, this message translates to:
  /// **'Large'**
  String get large;

  /// No description provided for @extraLarge.
  ///
  /// In en, this message translates to:
  /// **'Extra Large'**
  String get extraLarge;

  /// No description provided for @account.
  ///
  /// In en, this message translates to:
  /// **'Account'**
  String get account;

  /// No description provided for @signInWithEmail.
  ///
  /// In en, this message translates to:
  /// **'Sign in with Email'**
  String get signInWithEmail;

  /// No description provided for @createAccount.
  ///
  /// In en, this message translates to:
  /// **'Create Account'**
  String get createAccount;

  /// No description provided for @email.
  ///
  /// In en, this message translates to:
  /// **'Email'**
  String get email;

  /// No description provided for @fullName.
  ///
  /// In en, this message translates to:
  /// **'Full Name'**
  String get fullName;

  /// No description provided for @password.
  ///
  /// In en, this message translates to:
  /// **'Password'**
  String get password;

  /// No description provided for @confirmPassword.
  ///
  /// In en, this message translates to:
  /// **'Confirm Password'**
  String get confirmPassword;

  /// No description provided for @forgotPassword.
  ///
  /// In en, this message translates to:
  /// **'Forgot Password?'**
  String get forgotPassword;

  /// No description provided for @alreadyHaveAccount.
  ///
  /// In en, this message translates to:
  /// **'Already have an account?'**
  String get alreadyHaveAccount;

  /// No description provided for @dontHaveAccount.
  ///
  /// In en, this message translates to:
  /// **'Don\'t have an account?'**
  String get dontHaveAccount;

  /// No description provided for @signUp.
  ///
  /// In en, this message translates to:
  /// **'Sign Up'**
  String get signUp;

  /// No description provided for @signInGoogle.
  ///
  /// In en, this message translates to:
  /// **'Sign in with Google'**
  String get signInGoogle;

  /// No description provided for @orContinueWith.
  ///
  /// In en, this message translates to:
  /// **'or continue with'**
  String get orContinueWith;

  /// No description provided for @pleaseEnterEmail.
  ///
  /// In en, this message translates to:
  /// **'Please enter your email'**
  String get pleaseEnterEmail;

  /// No description provided for @pleaseEnterValidEmail.
  ///
  /// In en, this message translates to:
  /// **'Please enter a valid email'**
  String get pleaseEnterValidEmail;

  /// No description provided for @pleaseEnterPassword.
  ///
  /// In en, this message translates to:
  /// **'Please enter your password'**
  String get pleaseEnterPassword;

  /// No description provided for @passwordMinLength.
  ///
  /// In en, this message translates to:
  /// **'Password must be at least 6 characters'**
  String get passwordMinLength;

  /// No description provided for @passwordsDoNotMatch.
  ///
  /// In en, this message translates to:
  /// **'Passwords do not match'**
  String get passwordsDoNotMatch;

  /// No description provided for @signInFailed.
  ///
  /// In en, this message translates to:
  /// **'Sign in failed'**
  String get signInFailed;

  /// No description provided for @signUpFailed.
  ///
  /// In en, this message translates to:
  /// **'Sign up failed'**
  String get signUpFailed;

  /// No description provided for @resetPasswordSent.
  ///
  /// In en, this message translates to:
  /// **'Password reset email sent'**
  String get resetPasswordSent;

  /// No description provided for @signedInAs.
  ///
  /// In en, this message translates to:
  /// **'Signed in as {email}'**
  String signedInAs(String email);

  /// No description provided for @signOutConfirm.
  ///
  /// In en, this message translates to:
  /// **'Are you sure you want to sign out?'**
  String get signOutConfirm;

  /// No description provided for @basicInfo.
  ///
  /// In en, this message translates to:
  /// **'Basic Info'**
  String get basicInfo;

  /// No description provided for @cardStructure.
  ///
  /// In en, this message translates to:
  /// **'Card Structure'**
  String get cardStructure;

  /// No description provided for @cardStructureDesc.
  ///
  /// In en, this message translates to:
  /// **'Configure which fields appear on front and back of cards'**
  String get cardStructureDesc;

  /// No description provided for @frontSide.
  ///
  /// In en, this message translates to:
  /// **'Front Side'**
  String get frontSide;

  /// No description provided for @backSide.
  ///
  /// In en, this message translates to:
  /// **'Back Side'**
  String get backSide;

  /// No description provided for @dragToReorder.
  ///
  /// In en, this message translates to:
  /// **'• Drag handle (≡): reorder within section\n• Drag entire field: move to other section'**
  String get dragToReorder;

  /// No description provided for @imageDisplay.
  ///
  /// In en, this message translates to:
  /// **'Image Display'**
  String get imageDisplay;

  /// No description provided for @imageDisplayDesc.
  ///
  /// In en, this message translates to:
  /// **'Choose how images are displayed on cards'**
  String get imageDisplayDesc;

  /// No description provided for @noImage.
  ///
  /// In en, this message translates to:
  /// **'No Image'**
  String get noImage;

  /// No description provided for @bothSides.
  ///
  /// In en, this message translates to:
  /// **'Both Sides'**
  String get bothSides;

  /// No description provided for @frontOnly.
  ///
  /// In en, this message translates to:
  /// **'Front Only'**
  String get frontOnly;

  /// No description provided for @backOnly.
  ///
  /// In en, this message translates to:
  /// **'Back Only'**
  String get backOnly;

  /// No description provided for @fieldWord.
  ///
  /// In en, this message translates to:
  /// **'Word'**
  String get fieldWord;

  /// No description provided for @fieldPhonetic.
  ///
  /// In en, this message translates to:
  /// **'Phonetic'**
  String get fieldPhonetic;

  /// No description provided for @fieldMeaning.
  ///
  /// In en, this message translates to:
  /// **'Meaning'**
  String get fieldMeaning;

  /// No description provided for @fieldExample.
  ///
  /// In en, this message translates to:
  /// **'Example'**
  String get fieldExample;

  /// No description provided for @fieldNotes.
  ///
  /// In en, this message translates to:
  /// **'Notes'**
  String get fieldNotes;

  /// No description provided for @lockedField.
  ///
  /// In en, this message translates to:
  /// **'Locked'**
  String get lockedField;

  /// No description provided for @autoPlayTts.
  ///
  /// In en, this message translates to:
  /// **'Auto-play Pronunciation'**
  String get autoPlayTts;

  /// No description provided for @autoPlayTtsDesc.
  ///
  /// In en, this message translates to:
  /// **'Automatically play pronunciation when flipping cards'**
  String get autoPlayTtsDesc;

  /// No description provided for @ttsSpeechRate.
  ///
  /// In en, this message translates to:
  /// **'Reading Speed'**
  String get ttsSpeechRate;

  /// No description provided for @ttsSpeechRateDesc.
  ///
  /// In en, this message translates to:
  /// **'Adjust how fast text-to-speech reads words aloud'**
  String get ttsSpeechRateDesc;

  /// No description provided for @ttsVoice.
  ///
  /// In en, this message translates to:
  /// **'Voice'**
  String get ttsVoice;

  /// No description provided for @ttsVoiceDesc.
  ///
  /// In en, this message translates to:
  /// **'Choose which installed voice reads each language'**
  String get ttsVoiceDesc;

  /// No description provided for @ttsVoiceAddMore.
  ///
  /// In en, this message translates to:
  /// **'Install more voices…'**
  String get ttsVoiceAddMore;

  /// No description provided for @ttsVoiceNoneAvailable.
  ///
  /// In en, this message translates to:
  /// **'No voices installed for this language'**
  String get ttsVoiceNoneAvailable;

  /// No description provided for @ttsHelp.
  ///
  /// In en, this message translates to:
  /// **'TTS Installation Guide'**
  String get ttsHelp;

  /// No description provided for @ttsLanguagesMissing.
  ///
  /// In en, this message translates to:
  /// **'Missing TTS Languages'**
  String get ttsLanguagesMissing;

  /// No description provided for @ttsLanguagesMissingDesc.
  ///
  /// In en, this message translates to:
  /// **'The following languages are not available for text-to-speech:'**
  String get ttsLanguagesMissingDesc;

  /// No description provided for @ttsInstallInstructions.
  ///
  /// In en, this message translates to:
  /// **'How to install TTS voices (Windows):'**
  String get ttsInstallInstructions;

  /// No description provided for @ttsStepOpenSettings.
  ///
  /// In en, this message translates to:
  /// **'Open Windows Settings'**
  String get ttsStepOpenSettings;

  /// No description provided for @ttsStepTimeLanguage.
  ///
  /// In en, this message translates to:
  /// **'Go to Time & Language → Language'**
  String get ttsStepTimeLanguage;

  /// No description provided for @ttsStepAddLanguage.
  ///
  /// In en, this message translates to:
  /// **'Click \"Add a language\"'**
  String get ttsStepAddLanguage;

  /// No description provided for @ttsStepSelectLanguage.
  ///
  /// In en, this message translates to:
  /// **'Search and add the language (e.g., Japanese, Chinese)'**
  String get ttsStepSelectLanguage;

  /// No description provided for @ttsStepDownloadSpeech.
  ///
  /// In en, this message translates to:
  /// **'Click on the language → Options → Download \"Speech\"'**
  String get ttsStepDownloadSpeech;

  /// No description provided for @ttsStepRestartApp.
  ///
  /// In en, this message translates to:
  /// **'Restart VocabFlip'**
  String get ttsStepRestartApp;

  /// No description provided for @ttsGenericInstructions.
  ///
  /// In en, this message translates to:
  /// **'Please install TTS voices for your desired languages in your system settings.'**
  String get ttsGenericInstructions;

  /// No description provided for @dontShowAgain.
  ///
  /// In en, this message translates to:
  /// **'Don\'t show again'**
  String get dontShowAgain;

  /// No description provided for @ttsSettings.
  ///
  /// In en, this message translates to:
  /// **'TTS Settings'**
  String get ttsSettings;

  /// No description provided for @helper.
  ///
  /// In en, this message translates to:
  /// **'Help & Guides'**
  String get helper;

  /// No description provided for @resetTtsWarning.
  ///
  /// In en, this message translates to:
  /// **'Reset TTS Warning'**
  String get resetTtsWarning;

  /// No description provided for @resetTtsWarningDesc.
  ///
  /// In en, this message translates to:
  /// **'Show TTS installation warning again when entering decks'**
  String get resetTtsWarningDesc;

  /// No description provided for @ttsWarningReset.
  ///
  /// In en, this message translates to:
  /// **'TTS warning has been reset'**
  String get ttsWarningReset;

  /// No description provided for @close.
  ///
  /// In en, this message translates to:
  /// **'Close'**
  String get close;

  /// No description provided for @updateAvailable.
  ///
  /// In en, this message translates to:
  /// **'Update Available'**
  String get updateAvailable;

  /// No description provided for @updateRequired.
  ///
  /// In en, this message translates to:
  /// **'This update is required to continue using the app.'**
  String get updateRequired;

  /// No description provided for @autoCheckUpdates.
  ///
  /// In en, this message translates to:
  /// **'Auto-check for updates'**
  String get autoCheckUpdates;

  /// No description provided for @autoCheckUpdatesDesc.
  ///
  /// In en, this message translates to:
  /// **'Automatically check for updates when app starts'**
  String get autoCheckUpdatesDesc;

  /// No description provided for @downloadUpdate.
  ///
  /// In en, this message translates to:
  /// **'Download Update'**
  String get downloadUpdate;

  /// No description provided for @downloadingUpdate.
  ///
  /// In en, this message translates to:
  /// **'Downloading Update...'**
  String get downloadingUpdate;

  /// No description provided for @extractingUpdate.
  ///
  /// In en, this message translates to:
  /// **'Extracting Update...'**
  String get extractingUpdate;

  /// No description provided for @installing.
  ///
  /// In en, this message translates to:
  /// **'Installing...'**
  String get installing;

  /// No description provided for @restartToApply.
  ///
  /// In en, this message translates to:
  /// **'The update is ready. Restart the app to apply changes.'**
  String get restartToApply;

  /// No description provided for @restartNow.
  ///
  /// In en, this message translates to:
  /// **'Restart Now'**
  String get restartNow;

  /// No description provided for @currentVersion.
  ///
  /// In en, this message translates to:
  /// **'Current'**
  String get currentVersion;

  /// No description provided for @newVersion.
  ///
  /// In en, this message translates to:
  /// **'New'**
  String get newVersion;

  /// No description provided for @newLabel.
  ///
  /// In en, this message translates to:
  /// **'NEW'**
  String get newLabel;

  /// No description provided for @whatsNew.
  ///
  /// In en, this message translates to:
  /// **'What\'s New'**
  String get whatsNew;

  /// No description provided for @updateLater.
  ///
  /// In en, this message translates to:
  /// **'Later'**
  String get updateLater;

  /// No description provided for @skipVersion.
  ///
  /// In en, this message translates to:
  /// **'Skip This Version'**
  String get skipVersion;

  /// No description provided for @checkingForUpdates.
  ///
  /// In en, this message translates to:
  /// **'Tap to check for updates'**
  String get checkingForUpdates;

  /// No description provided for @updateFailed.
  ///
  /// In en, this message translates to:
  /// **'Update Failed'**
  String get updateFailed;

  /// No description provided for @updateAvailableVersion.
  ///
  /// In en, this message translates to:
  /// **'Version {version} available'**
  String updateAvailableVersion(String version);

  /// No description provided for @support.
  ///
  /// In en, this message translates to:
  /// **'Support'**
  String get support;

  /// No description provided for @donate.
  ///
  /// In en, this message translates to:
  /// **'Donate'**
  String get donate;

  /// No description provided for @donateDesc.
  ///
  /// In en, this message translates to:
  /// **'Support the developer'**
  String get donateDesc;

  /// No description provided for @donateMessage.
  ///
  /// In en, this message translates to:
  /// **'If you find this app helpful, consider buying me a coffee! Your support helps keep this project alive.'**
  String get donateMessage;

  /// No description provided for @donateBank.
  ///
  /// In en, this message translates to:
  /// **'Vietcombank - Scan QR to donate'**
  String get donateBank;

  /// No description provided for @bankAccountNumber.
  ///
  /// In en, this message translates to:
  /// **'Acc No: 0071000718658'**
  String get bankAccountNumber;

  /// No description provided for @bankAccountHolder.
  ///
  /// In en, this message translates to:
  /// **'Holder: NGUYEN ANH DUC'**
  String get bankAccountHolder;

  /// No description provided for @copyAccountNumber.
  ///
  /// In en, this message translates to:
  /// **'Copy Account No.'**
  String get copyAccountNumber;

  /// No description provided for @accountNumberCopied.
  ///
  /// In en, this message translates to:
  /// **'Account number copied to clipboard'**
  String get accountNumberCopied;

  /// No description provided for @saveQrImage.
  ///
  /// In en, this message translates to:
  /// **'Save QR Image'**
  String get saveQrImage;

  /// No description provided for @qrSaved.
  ///
  /// In en, this message translates to:
  /// **'QR image saved'**
  String get qrSaved;

  /// No description provided for @qrSaveFailed.
  ///
  /// In en, this message translates to:
  /// **'Failed to save QR image'**
  String get qrSaveFailed;

  /// No description provided for @importFromExcel.
  ///
  /// In en, this message translates to:
  /// **'Import from Excel'**
  String get importFromExcel;

  /// No description provided for @exportToExcel.
  ///
  /// In en, this message translates to:
  /// **'Export to Excel'**
  String get exportToExcel;

  /// No description provided for @errorExportingExcel.
  ///
  /// In en, this message translates to:
  /// **'Error exporting to Excel'**
  String get errorExportingExcel;

  /// No description provided for @excelFileInUse.
  ///
  /// In en, this message translates to:
  /// **'The file is currently open in another program. Please close it and try again.'**
  String get excelFileInUse;

  /// No description provided for @noCardsToImport.
  ///
  /// In en, this message translates to:
  /// **'No cards to import'**
  String get noCardsToImport;

  /// No description provided for @importSummary.
  ///
  /// In en, this message translates to:
  /// **'Import Summary:'**
  String get importSummary;

  /// No description provided for @newCardsToAdd.
  ///
  /// In en, this message translates to:
  /// **'New cards to add'**
  String get newCardsToAdd;

  /// No description provided for @cardsToUpdate.
  ///
  /// In en, this message translates to:
  /// **'Cards to update'**
  String get cardsToUpdate;

  /// No description provided for @errorsFound.
  ///
  /// In en, this message translates to:
  /// **'Errors found'**
  String get errorsFound;

  /// No description provided for @importN.
  ///
  /// In en, this message translates to:
  /// **'Import {count} cards'**
  String importN(int count);

  /// No description provided for @importingCards.
  ///
  /// In en, this message translates to:
  /// **'Importing cards...'**
  String get importingCards;

  /// No description provided for @excelExportedSuccess.
  ///
  /// In en, this message translates to:
  /// **'Excel file exported and folder opened'**
  String get excelExportedSuccess;

  /// No description provided for @excelFromDifferentDeck.
  ///
  /// In en, this message translates to:
  /// **'This file was exported from a different deck: \"{deckName}\". Do you want to continue?'**
  String excelFromDifferentDeck(String deckName);

  /// No description provided for @continueImport.
  ///
  /// In en, this message translates to:
  /// **'Continue'**
  String get continueImport;

  /// No description provided for @warning.
  ///
  /// In en, this message translates to:
  /// **'Warning'**
  String get warning;

  /// No description provided for @importCompleted.
  ///
  /// In en, this message translates to:
  /// **'Import completed: {added} added, {updated} updated'**
  String importCompleted(int added, int updated);

  /// No description provided for @googleDriveBackup.
  ///
  /// In en, this message translates to:
  /// **'Google Drive Backup'**
  String get googleDriveBackup;

  /// No description provided for @notConnectedToGoogleDrive.
  ///
  /// In en, this message translates to:
  /// **'Not Connected to Google Drive'**
  String get notConnectedToGoogleDrive;

  /// No description provided for @connectToBackupData.
  ///
  /// In en, this message translates to:
  /// **'Connect to backup and restore your flashcard data'**
  String get connectToBackupData;

  /// No description provided for @connectGoogleDrive.
  ///
  /// In en, this message translates to:
  /// **'Connect to Google Drive'**
  String get connectGoogleDrive;

  /// No description provided for @connectedAs.
  ///
  /// In en, this message translates to:
  /// **'Connected as'**
  String get connectedAs;

  /// No description provided for @disconnect.
  ///
  /// In en, this message translates to:
  /// **'Disconnect'**
  String get disconnect;

  /// No description provided for @createBackup.
  ///
  /// In en, this message translates to:
  /// **'Create Backup'**
  String get createBackup;

  /// No description provided for @availableBackups.
  ///
  /// In en, this message translates to:
  /// **'Available Backups'**
  String get availableBackups;

  /// No description provided for @noBackupsYet.
  ///
  /// In en, this message translates to:
  /// **'No Backups Yet'**
  String get noBackupsYet;

  /// No description provided for @createFirstBackup.
  ///
  /// In en, this message translates to:
  /// **'Create your first backup to protect your data'**
  String get createFirstBackup;

  /// No description provided for @creatingBackup.
  ///
  /// In en, this message translates to:
  /// **'Creating Backup'**
  String get creatingBackup;

  /// No description provided for @restoringBackup.
  ///
  /// In en, this message translates to:
  /// **'Restoring Backup'**
  String get restoringBackup;

  /// No description provided for @backupComplete.
  ///
  /// In en, this message translates to:
  /// **'Backup Complete'**
  String get backupComplete;

  /// No description provided for @backupFailed.
  ///
  /// In en, this message translates to:
  /// **'Backup Failed'**
  String get backupFailed;

  /// No description provided for @restoreComplete.
  ///
  /// In en, this message translates to:
  /// **'Restore Complete'**
  String get restoreComplete;

  /// No description provided for @restoreFailed.
  ///
  /// In en, this message translates to:
  /// **'Restore Failed'**
  String get restoreFailed;

  /// No description provided for @backupSuccessMessage.
  ///
  /// In en, this message translates to:
  /// **'Successfully backed up {deckCount} decks with {cardCount} cards'**
  String backupSuccessMessage(int deckCount, int cardCount);

  /// No description provided for @restoreSuccessMessage.
  ///
  /// In en, this message translates to:
  /// **'Restored {deckCount} decks with {cardCount} cards'**
  String restoreSuccessMessage(int deckCount, int cardCount);

  /// No description provided for @decksSkipped.
  ///
  /// In en, this message translates to:
  /// **'{count} existing decks were skipped'**
  String decksSkipped(int count);

  /// No description provided for @restoreBackup.
  ///
  /// In en, this message translates to:
  /// **'Restore Backup'**
  String get restoreBackup;

  /// No description provided for @backupInfo.
  ///
  /// In en, this message translates to:
  /// **'Backup from {date}\n{deckCount} decks, {cardCount} cards'**
  String backupInfo(String date, int deckCount, int cardCount);

  /// No description provided for @selectRestoreMode.
  ///
  /// In en, this message translates to:
  /// **'Select restore mode:'**
  String get selectRestoreMode;

  /// No description provided for @restoreModeMerge.
  ///
  /// In en, this message translates to:
  /// **'Merge with existing'**
  String get restoreModeMerge;

  /// No description provided for @restoreModeMergeDesc.
  ///
  /// In en, this message translates to:
  /// **'Keep existing decks, add new ones'**
  String get restoreModeMergeDesc;

  /// No description provided for @restoreModeReplace.
  ///
  /// In en, this message translates to:
  /// **'Replace existing'**
  String get restoreModeReplace;

  /// No description provided for @restoreModeReplaceDesc.
  ///
  /// In en, this message translates to:
  /// **'Delete and replace matching decks'**
  String get restoreModeReplaceDesc;

  /// No description provided for @restoreModeRename.
  ///
  /// In en, this message translates to:
  /// **'Rename if duplicate'**
  String get restoreModeRename;

  /// No description provided for @restoreModeRenameDesc.
  ///
  /// In en, this message translates to:
  /// **'Automatically append time to duplicate deck names'**
  String get restoreModeRenameDesc;

  /// No description provided for @deleteBackup.
  ///
  /// In en, this message translates to:
  /// **'Delete Backup'**
  String get deleteBackup;

  /// No description provided for @deleteBackupConfirm.
  ///
  /// In en, this message translates to:
  /// **'Are you sure you want to delete the backup from {date}?'**
  String deleteBackupConfirm(String date);

  /// No description provided for @backupDeleted.
  ///
  /// In en, this message translates to:
  /// **'Backup deleted'**
  String get backupDeleted;

  /// No description provided for @backupSummary.
  ///
  /// In en, this message translates to:
  /// **'{deckCount} decks, {cardCount} cards ({size})'**
  String backupSummary(int deckCount, int cardCount, String size);

  /// No description provided for @editProfile.
  ///
  /// In en, this message translates to:
  /// **'Edit Profile'**
  String get editProfile;

  /// No description provided for @profileUpdated.
  ///
  /// In en, this message translates to:
  /// **'Profile updated'**
  String get profileUpdated;

  /// No description provided for @nicknameTaken.
  ///
  /// In en, this message translates to:
  /// **'This nickname is already taken'**
  String get nicknameTaken;

  /// No description provided for @selectAvatar.
  ///
  /// In en, this message translates to:
  /// **'Select Avatar'**
  String get selectAvatar;

  /// No description provided for @nickname.
  ///
  /// In en, this message translates to:
  /// **'Nickname'**
  String get nickname;

  /// No description provided for @enterNickname.
  ///
  /// In en, this message translates to:
  /// **'Enter your nickname'**
  String get enterNickname;

  /// No description provided for @gender.
  ///
  /// In en, this message translates to:
  /// **'Gender'**
  String get gender;

  /// No description provided for @bio.
  ///
  /// In en, this message translates to:
  /// **'Bio'**
  String get bio;

  /// No description provided for @enterBio.
  ///
  /// In en, this message translates to:
  /// **'Write something about yourself'**
  String get enterBio;

  /// No description provided for @manageAccount.
  ///
  /// In en, this message translates to:
  /// **'Manage Account'**
  String get manageAccount;

  /// No description provided for @genderMale.
  ///
  /// In en, this message translates to:
  /// **'Male'**
  String get genderMale;

  /// No description provided for @genderFemale.
  ///
  /// In en, this message translates to:
  /// **'Female'**
  String get genderFemale;

  /// No description provided for @genderOther.
  ///
  /// In en, this message translates to:
  /// **'Other'**
  String get genderOther;

  /// No description provided for @genderPreferNotToSay.
  ///
  /// In en, this message translates to:
  /// **'Prefer not to say'**
  String get genderPreferNotToSay;

  /// No description provided for @enterDeckId.
  ///
  /// In en, this message translates to:
  /// **'Enter deck ID...'**
  String get enterDeckId;

  /// No description provided for @importById.
  ///
  /// In en, this message translates to:
  /// **'Import by ID'**
  String get importById;

  /// No description provided for @uploadingImages.
  ///
  /// In en, this message translates to:
  /// **'Uploading images {completed}/{total}...'**
  String uploadingImages(int completed, int total);

  /// No description provided for @downloadingImages.
  ///
  /// In en, this message translates to:
  /// **'Downloading images {completed}/{total}...'**
  String downloadingImages(int completed, int total);

  /// No description provided for @imageUploadFailed.
  ///
  /// In en, this message translates to:
  /// **'{count} image(s) failed to upload'**
  String imageUploadFailed(int count);

  /// No description provided for @shareDeckId.
  ///
  /// In en, this message translates to:
  /// **'Share Deck ID'**
  String get shareDeckId;

  /// No description provided for @copyDeckIdToShare.
  ///
  /// In en, this message translates to:
  /// **'Copy deck ID so others can import it'**
  String get copyDeckIdToShare;

  /// No description provided for @deckIdCopied.
  ///
  /// In en, this message translates to:
  /// **'Deck ID copied to clipboard'**
  String get deckIdCopied;

  /// No description provided for @deckImage.
  ///
  /// In en, this message translates to:
  /// **'Deck Image'**
  String get deckImage;

  /// No description provided for @selectDeckToPublish.
  ///
  /// In en, this message translates to:
  /// **'Select a deck to publish'**
  String get selectDeckToPublish;

  /// No description provided for @allDecksPublished.
  ///
  /// In en, this message translates to:
  /// **'All your decks are already published'**
  String get allDecksPublished;

  /// No description provided for @sortBy.
  ///
  /// In en, this message translates to:
  /// **'Sort by'**
  String get sortBy;

  /// No description provided for @sortNameAZ.
  ///
  /// In en, this message translates to:
  /// **'Name (A-Z)'**
  String get sortNameAZ;

  /// No description provided for @sortNameZA.
  ///
  /// In en, this message translates to:
  /// **'Name (Z-A)'**
  String get sortNameZA;

  /// No description provided for @sortMostCards.
  ///
  /// In en, this message translates to:
  /// **'Most Cards'**
  String get sortMostCards;

  /// No description provided for @sortMostDue.
  ///
  /// In en, this message translates to:
  /// **'Most Due'**
  String get sortMostDue;

  /// No description provided for @sortRecentlyUpdated.
  ///
  /// In en, this message translates to:
  /// **'Recently Updated'**
  String get sortRecentlyUpdated;

  /// No description provided for @sortOldest.
  ///
  /// In en, this message translates to:
  /// **'Oldest'**
  String get sortOldest;

  /// No description provided for @noMatchingDecks.
  ///
  /// In en, this message translates to:
  /// **'No matching decks'**
  String get noMatchingDecks;

  /// No description provided for @clearFilters.
  ///
  /// In en, this message translates to:
  /// **'Clear Filters'**
  String get clearFilters;

  /// No description provided for @reimportDeck.
  ///
  /// In en, this message translates to:
  /// **'Re-import to local'**
  String get reimportDeck;

  /// No description provided for @reimportDescription.
  ///
  /// In en, this message translates to:
  /// **'Local deck was deleted. Re-import from published version.'**
  String get reimportDescription;

  /// No description provided for @reimportSuccess.
  ///
  /// In en, this message translates to:
  /// **'Deck re-imported successfully'**
  String get reimportSuccess;

  /// No description provided for @viewReviews.
  ///
  /// In en, this message translates to:
  /// **'View Reviews'**
  String get viewReviews;

  /// No description provided for @filterByRating.
  ///
  /// In en, this message translates to:
  /// **'Filter by rating'**
  String get filterByRating;

  /// No description provided for @allRatings.
  ///
  /// In en, this message translates to:
  /// **'All'**
  String get allRatings;

  /// No description provided for @flashcards.
  ///
  /// In en, this message translates to:
  /// **'Flashcards'**
  String get flashcards;

  /// No description provided for @enterYourNickname.
  ///
  /// In en, this message translates to:
  /// **'Your nickname (optional)'**
  String get enterYourNickname;

  /// No description provided for @noReviewsYet.
  ///
  /// In en, this message translates to:
  /// **'No reviews yet'**
  String get noReviewsYet;

  /// No description provided for @nStarRating.
  ///
  /// In en, this message translates to:
  /// **'{count}★'**
  String nStarRating(int count);

  /// No description provided for @feedbackTitle.
  ///
  /// In en, this message translates to:
  /// **'Send Feedback'**
  String get feedbackTitle;

  /// No description provided for @feedbackCategoryLabel.
  ///
  /// In en, this message translates to:
  /// **'Category'**
  String get feedbackCategoryLabel;

  /// No description provided for @feedbackCategoryBug.
  ///
  /// In en, this message translates to:
  /// **'Bug Report'**
  String get feedbackCategoryBug;

  /// No description provided for @feedbackCategoryFeature.
  ///
  /// In en, this message translates to:
  /// **'Feature Request'**
  String get feedbackCategoryFeature;

  /// No description provided for @feedbackCategoryGeneral.
  ///
  /// In en, this message translates to:
  /// **'General Feedback'**
  String get feedbackCategoryGeneral;

  /// No description provided for @feedbackCategoryOther.
  ///
  /// In en, this message translates to:
  /// **'Other'**
  String get feedbackCategoryOther;

  /// No description provided for @feedbackMessageHint.
  ///
  /// In en, this message translates to:
  /// **'Your feedback'**
  String get feedbackMessageHint;

  /// No description provided for @feedbackEmailHint.
  ///
  /// In en, this message translates to:
  /// **'Email (optional)'**
  String get feedbackEmailHint;

  /// No description provided for @feedbackEmailHelper.
  ///
  /// In en, this message translates to:
  /// **'Only if you\'d like a reply'**
  String get feedbackEmailHelper;

  /// No description provided for @feedbackSubmit.
  ///
  /// In en, this message translates to:
  /// **'Submit'**
  String get feedbackSubmit;

  /// No description provided for @feedbackSuccess.
  ///
  /// In en, this message translates to:
  /// **'Thank you for your feedback!'**
  String get feedbackSuccess;

  /// No description provided for @feedbackError.
  ///
  /// In en, this message translates to:
  /// **'Failed to send feedback. Please try again.'**
  String get feedbackError;

  /// No description provided for @feedbackMessageRequired.
  ///
  /// In en, this message translates to:
  /// **'Please enter your feedback'**
  String get feedbackMessageRequired;

  /// No description provided for @adminSection.
  ///
  /// In en, this message translates to:
  /// **'Admin'**
  String get adminSection;

  /// No description provided for @adminFeedback.
  ///
  /// In en, this message translates to:
  /// **'User Feedback'**
  String get adminFeedback;

  /// No description provided for @noFeedbackYet.
  ///
  /// In en, this message translates to:
  /// **'No feedback received yet'**
  String get noFeedbackYet;

  /// No description provided for @nNewFeedback.
  ///
  /// In en, this message translates to:
  /// **'{count} new'**
  String nNewFeedback(int count);

  /// No description provided for @multipleChoice.
  ///
  /// In en, this message translates to:
  /// **'Multiple Choice'**
  String get multipleChoice;

  /// No description provided for @typeAnswer.
  ///
  /// In en, this message translates to:
  /// **'Type Answer'**
  String get typeAnswer;

  /// No description provided for @weakWords.
  ///
  /// In en, this message translates to:
  /// **'Weak Words Practice'**
  String get weakWords;

  /// No description provided for @weakWordsDesc.
  ///
  /// In en, this message translates to:
  /// **'Practice words you have struggled with'**
  String get weakWordsDesc;

  /// No description provided for @classicFlip.
  ///
  /// In en, this message translates to:
  /// **'Classic Flip'**
  String get classicFlip;

  /// No description provided for @studyMode.
  ///
  /// In en, this message translates to:
  /// **'Study Mode'**
  String get studyMode;

  /// No description provided for @typeYourAnswer.
  ///
  /// In en, this message translates to:
  /// **'Type your answer...'**
  String get typeYourAnswer;

  /// No description provided for @check.
  ///
  /// In en, this message translates to:
  /// **'Check'**
  String get check;

  /// No description provided for @correct.
  ///
  /// In en, this message translates to:
  /// **'Correct!'**
  String get correct;

  /// No description provided for @incorrect.
  ///
  /// In en, this message translates to:
  /// **'Incorrect!'**
  String get incorrect;

  /// No description provided for @startWeakWords.
  ///
  /// In en, this message translates to:
  /// **'Start Weak Words Practice'**
  String get startWeakWords;

  /// No description provided for @aiMnemonic.
  ///
  /// In en, this message translates to:
  /// **'AI Mnemonic'**
  String get aiMnemonic;

  /// No description provided for @generateMnemonic.
  ///
  /// In en, this message translates to:
  /// **'Generate Mnemonic'**
  String get generateMnemonic;

  /// No description provided for @generatingMnemonic.
  ///
  /// In en, this message translates to:
  /// **'Generating...'**
  String get generatingMnemonic;

  /// No description provided for @addMnemonicToNotes.
  ///
  /// In en, this message translates to:
  /// **'Add to Notes'**
  String get addMnemonicToNotes;

  /// No description provided for @aiCardGenerator.
  ///
  /// In en, this message translates to:
  /// **'AI Card Generator'**
  String get aiCardGenerator;

  /// No description provided for @generateCards.
  ///
  /// In en, this message translates to:
  /// **'Generate Cards'**
  String get generateCards;

  /// No description provided for @textToGenerateCards.
  ///
  /// In en, this message translates to:
  /// **'Paste text or article link here...'**
  String get textToGenerateCards;

  /// No description provided for @generatingCards.
  ///
  /// In en, this message translates to:
  /// **'Generating cards...'**
  String get generatingCards;

  /// No description provided for @reviewDraftCards.
  ///
  /// In en, this message translates to:
  /// **'Review Draft Cards'**
  String get reviewDraftCards;

  /// No description provided for @approve.
  ///
  /// In en, this message translates to:
  /// **'Approve'**
  String get approve;

  /// No description provided for @reject.
  ///
  /// In en, this message translates to:
  /// **'Reject'**
  String get reject;

  /// No description provided for @saveApprovedCards.
  ///
  /// In en, this message translates to:
  /// **'Save Approved Cards'**
  String get saveApprovedCards;

  /// No description provided for @selectDeckForCards.
  ///
  /// In en, this message translates to:
  /// **'Select Deck for Cards'**
  String get selectDeckForCards;

  /// No description provided for @allCardsReviewed.
  ///
  /// In en, this message translates to:
  /// **'All cards reviewed!'**
  String get allCardsReviewed;

  /// No description provided for @seeAll.
  ///
  /// In en, this message translates to:
  /// **'See All'**
  String get seeAll;

  /// No description provided for @balanceCredits.
  ///
  /// In en, this message translates to:
  /// **'Balance: {count} credits'**
  String balanceCredits(int count);

  /// No description provided for @topupCredit.
  ///
  /// In en, this message translates to:
  /// **'Top up'**
  String get topupCredit;

  /// No description provided for @advancedLearningScience.
  ///
  /// In en, this message translates to:
  /// **'Advanced Learning Science'**
  String get advancedLearningScience;

  /// No description provided for @advancedLearningScienceDesc.
  ///
  /// In en, this message translates to:
  /// **'Semantic shuffle & fatigue detection (Experimental)'**
  String get advancedLearningScienceDesc;

  /// No description provided for @brainFatigueDetected.
  ///
  /// In en, this message translates to:
  /// **'Brain Fatigue Detected'**
  String get brainFatigueDetected;

  /// No description provided for @brainFatigueDesc.
  ///
  /// In en, this message translates to:
  /// **'You are answering very quickly and getting several incorrect. Taking a 5-minute break will help consolidate your memory.'**
  String get brainFatigueDesc;

  /// No description provided for @keepGoing.
  ///
  /// In en, this message translates to:
  /// **'Keep going'**
  String get keepGoing;

  /// No description provided for @takeABreak.
  ///
  /// In en, this message translates to:
  /// **'Take a break'**
  String get takeABreak;

  /// No description provided for @rateThisDeck.
  ///
  /// In en, this message translates to:
  /// **'Rate this deck'**
  String get rateThisDeck;

  /// No description provided for @reviewOptional.
  ///
  /// In en, this message translates to:
  /// **'Review (optional)'**
  String get reviewOptional;

  /// No description provided for @shareThoughts.
  ///
  /// In en, this message translates to:
  /// **'Share your thoughts about this deck...'**
  String get shareThoughts;

  /// No description provided for @couldNotLoadQr.
  ///
  /// In en, this message translates to:
  /// **'Could not load QR code'**
  String get couldNotLoadQr;

  /// No description provided for @submit.
  ///
  /// In en, this message translates to:
  /// **'Submit'**
  String get submit;

  /// No description provided for @writingPractice.
  ///
  /// In en, this message translates to:
  /// **'Writing Practice'**
  String get writingPractice;

  /// No description provided for @replayStroke.
  ///
  /// In en, this message translates to:
  /// **'Replay'**
  String get replayStroke;

  /// No description provided for @showHint.
  ///
  /// In en, this message translates to:
  /// **'Hint'**
  String get showHint;

  /// No description provided for @resetStroke.
  ///
  /// In en, this message translates to:
  /// **'Reset'**
  String get resetStroke;

  /// No description provided for @correctStroke.
  ///
  /// In en, this message translates to:
  /// **'Correct!'**
  String get correctStroke;

  /// No description provided for @wrongDirection.
  ///
  /// In en, this message translates to:
  /// **'Wrong direction'**
  String get wrongDirection;

  /// No description provided for @wrongOrder.
  ///
  /// In en, this message translates to:
  /// **'Wrong stroke order'**
  String get wrongOrder;

  /// No description provided for @wrongStart.
  ///
  /// In en, this message translates to:
  /// **'Wrong starting point'**
  String get wrongStart;

  /// No description provided for @wrongEnd.
  ///
  /// In en, this message translates to:
  /// **'Wrong ending point'**
  String get wrongEnd;

  /// No description provided for @inaccurateStroke.
  ///
  /// In en, this message translates to:
  /// **'Inaccurate stroke'**
  String get inaccurateStroke;

  /// No description provided for @strokeTooShort.
  ///
  /// In en, this message translates to:
  /// **'Stroke is too short'**
  String get strokeTooShort;

  /// No description provided for @characterProgress.
  ///
  /// In en, this message translates to:
  /// **'Character {current} of {total}'**
  String characterProgress(int current, int total);

  /// No description provided for @skippedUnsupported.
  ///
  /// In en, this message translates to:
  /// **'Skipped {count} unsupported'**
  String skippedUnsupported(int count);

  /// No description provided for @nextCharacter.
  ///
  /// In en, this message translates to:
  /// **'Next Character'**
  String get nextCharacter;

  /// No description provided for @strokeDataUnavailable.
  ///
  /// In en, this message translates to:
  /// **'Stroke data is not available for this character.'**
  String get strokeDataUnavailable;

  /// No description provided for @gentle.
  ///
  /// In en, this message translates to:
  /// **'Gentle'**
  String get gentle;

  /// No description provided for @standardPractice.
  ///
  /// In en, this message translates to:
  /// **'Standard'**
  String get standardPractice;

  /// No description provided for @strict.
  ///
  /// In en, this message translates to:
  /// **'Strict'**
  String get strict;

  /// No description provided for @validationProfile.
  ///
  /// In en, this message translates to:
  /// **'Leniency'**
  String get validationProfile;

  /// No description provided for @aiGenerateCards.
  ///
  /// In en, this message translates to:
  /// **'AI Generate Cards'**
  String get aiGenerateCards;

  /// No description provided for @aiGenerateCardsDesc.
  ///
  /// In en, this message translates to:
  /// **'Describe the topic or requirements for cards'**
  String get aiGenerateCardsDesc;

  /// No description provided for @aiPromptHint.
  ///
  /// In en, this message translates to:
  /// **'e.g., Common greetings in Japanese for beginners...'**
  String get aiPromptHint;

  /// No description provided for @cardCount.
  ///
  /// In en, this message translates to:
  /// **'Card Count'**
  String get cardCount;

  /// No description provided for @maxCards.
  ///
  /// In en, this message translates to:
  /// **'Max {count}'**
  String maxCards(int count);

  /// No description provided for @includeExamples.
  ///
  /// In en, this message translates to:
  /// **'Include Examples'**
  String get includeExamples;

  /// No description provided for @includeExamplesDesc.
  ///
  /// In en, this message translates to:
  /// **'Automatically generate example sentences with translations for each word'**
  String get includeExamplesDesc;

  /// No description provided for @includeNotes.
  ///
  /// In en, this message translates to:
  /// **'Include Notes'**
  String get includeNotes;

  /// No description provided for @includeNotesDesc.
  ///
  /// In en, this message translates to:
  /// **'Add grammar explanations, parts of speech, or extra details'**
  String get includeNotesDesc;

  /// No description provided for @appTypographySettings.
  ///
  /// In en, this message translates to:
  /// **'App Font & Size'**
  String get appTypographySettings;

  /// No description provided for @appFontFamily.
  ///
  /// In en, this message translates to:
  /// **'Font Family'**
  String get appFontFamily;

  /// No description provided for @appFontSize.
  ///
  /// In en, this message translates to:
  /// **'Font Size'**
  String get appFontSize;

  /// No description provided for @aiModel.
  ///
  /// In en, this message translates to:
  /// **'AI Model'**
  String get aiModel;

  /// No description provided for @modelPro.
  ///
  /// In en, this message translates to:
  /// **'Gemini 3.1 Pro'**
  String get modelPro;

  /// No description provided for @modelFlash.
  ///
  /// In en, this message translates to:
  /// **'Gemini 3 Flash'**
  String get modelFlash;

  /// No description provided for @modelFlash35.
  ///
  /// In en, this message translates to:
  /// **'Gemini 3.5 Flash'**
  String get modelFlash35;

  /// No description provided for @dailyFreeFlash.
  ///
  /// In en, this message translates to:
  /// **'1 free use daily'**
  String get dailyFreeFlash;

  /// No description provided for @freeUsesRemaining.
  ///
  /// In en, this message translates to:
  /// **'{count} free use today for Gemini 3 Flash'**
  String freeUsesRemaining(int count);

  /// No description provided for @costsOneCredit.
  ///
  /// In en, this message translates to:
  /// **'Costs 1 credit per use'**
  String get costsOneCredit;

  /// No description provided for @creditsPerUse.
  ///
  /// In en, this message translates to:
  /// **'{count} credits/use'**
  String creditsPerUse(int count);

  /// No description provided for @noFreeUsesLeft.
  ///
  /// In en, this message translates to:
  /// **'No free uses left'**
  String get noFreeUsesLeft;

  /// No description provided for @insufficientCredits.
  ///
  /// In en, this message translates to:
  /// **'Insufficient credits'**
  String get insufficientCredits;

  /// No description provided for @generate.
  ///
  /// In en, this message translates to:
  /// **'Generate'**
  String get generate;

  /// No description provided for @generating.
  ///
  /// In en, this message translates to:
  /// **'Generating...'**
  String get generating;

  /// No description provided for @aiGeneratedCards.
  ///
  /// In en, this message translates to:
  /// **'AI Generated Cards'**
  String get aiGeneratedCards;

  /// No description provided for @selectCardsToAdd.
  ///
  /// In en, this message translates to:
  /// **'Select cards to add to your deck'**
  String get selectCardsToAdd;

  /// No description provided for @selectAll.
  ///
  /// In en, this message translates to:
  /// **'Select All'**
  String get selectAll;

  /// No description provided for @deselectAll.
  ///
  /// In en, this message translates to:
  /// **'Deselect All'**
  String get deselectAll;

  /// No description provided for @addSelectedCards.
  ///
  /// In en, this message translates to:
  /// **'Add {count} Cards'**
  String addSelectedCards(int count);

  /// No description provided for @noCardsGenerated.
  ///
  /// In en, this message translates to:
  /// **'No cards were generated'**
  String get noCardsGenerated;

  /// No description provided for @cardsAddedSuccess.
  ///
  /// In en, this message translates to:
  /// **'{count} cards added to deck'**
  String cardsAddedSuccess(int count);

  /// No description provided for @aiGenerationFailed.
  ///
  /// In en, this message translates to:
  /// **'Failed to generate cards'**
  String get aiGenerationFailed;

  /// No description provided for @pleaseEnterPrompt.
  ///
  /// In en, this message translates to:
  /// **'Please describe what cards you want'**
  String get pleaseEnterPrompt;

  /// No description provided for @requiresSignIn.
  ///
  /// In en, this message translates to:
  /// **'Sign in required'**
  String get requiresSignIn;

  /// No description provided for @signInToUseAi.
  ///
  /// In en, this message translates to:
  /// **'Please sign in to use AI card generation'**
  String get signInToUseAi;

  /// No description provided for @shareDeckIdMenu.
  ///
  /// In en, this message translates to:
  /// **'Share Deck ID'**
  String get shareDeckIdMenu;

  /// No description provided for @deleteDeckMenu.
  ///
  /// In en, this message translates to:
  /// **'Delete Deck'**
  String get deleteDeckMenu;

  /// No description provided for @promptSuggestionsTitle.
  ///
  /// In en, this message translates to:
  /// **'Prompt Suggestions'**
  String get promptSuggestionsTitle;

  /// No description provided for @promptSuggestion1.
  ///
  /// In en, this message translates to:
  /// **'Generate essential daily conversational phrases for beginners, including greetings, self-introductions, and basic questions.'**
  String get promptSuggestion1;

  /// No description provided for @promptSuggestion2.
  ///
  /// In en, this message translates to:
  /// **'Create professional business vocabulary and sentence templates commonly used for writing emails to clients or partners.'**
  String get promptSuggestion2;

  /// No description provided for @promptSuggestion3.
  ///
  /// In en, this message translates to:
  /// **'Generate vocabulary related to food, ingredients, and useful phrases for ordering meals and asking for the bill at a restaurant.'**
  String get promptSuggestion3;

  /// No description provided for @promptSuggestion4.
  ///
  /// In en, this message translates to:
  /// **'Create a list of common slang words and idioms used in everyday casual communication by native speakers.'**
  String get promptSuggestion4;

  /// No description provided for @promptSuggestion5.
  ///
  /// In en, this message translates to:
  /// **'Generate technical vocabulary and terms related to software engineering, programming, and IT troubleshooting.'**
  String get promptSuggestion5;

  /// No description provided for @useThisPrompt.
  ///
  /// In en, this message translates to:
  /// **'Use this'**
  String get useThisPrompt;

  /// No description provided for @noteInstructionsHint.
  ///
  /// In en, this message translates to:
  /// **'Instructions for notes (optional)'**
  String get noteInstructionsHint;

  /// No description provided for @noteInstructionsDesc.
  ///
  /// In en, this message translates to:
  /// **'e.g., Add synonyms, grammar points, or politeness levels'**
  String get noteInstructionsDesc;

  /// No description provided for @unpublishLocalMissingWarning.
  ///
  /// In en, this message translates to:
  /// **'This deck does not exist on your local device. If you unpublish it, you will lose it permanently. We recommend importing it back to your device first. Do you still want to unpublish?'**
  String get unpublishLocalMissingWarning;

  /// No description provided for @localCopyMissing.
  ///
  /// In en, this message translates to:
  /// **'Local Copy Missing'**
  String get localCopyMissing;

  /// No description provided for @playStrokeOrder.
  ///
  /// In en, this message translates to:
  /// **'Stroke Order'**
  String get playStrokeOrder;

  /// No description provided for @syncQueueTitle.
  ///
  /// In en, this message translates to:
  /// **'Offline Sync'**
  String get syncQueueTitle;

  /// No description provided for @syncingChanges.
  ///
  /// In en, this message translates to:
  /// **'Syncing...'**
  String get syncingChanges;

  /// No description provided for @syncPendingCount.
  ///
  /// In en, this message translates to:
  /// **'{count} pending'**
  String syncPendingCount(int count);

  /// No description provided for @syncFailedCount.
  ///
  /// In en, this message translates to:
  /// **'{count} sync failed'**
  String syncFailedCount(int count);

  /// No description provided for @syncPaused.
  ///
  /// In en, this message translates to:
  /// **'Sync paused'**
  String get syncPaused;

  /// No description provided for @syncPendingSummary.
  ///
  /// In en, this message translates to:
  /// **'{count} offline changes waiting to sync'**
  String syncPendingSummary(int count);

  /// No description provided for @syncNow.
  ///
  /// In en, this message translates to:
  /// **'Sync now'**
  String get syncNow;

  /// No description provided for @syncFailedItemsTitle.
  ///
  /// In en, this message translates to:
  /// **'Failed sync items ({count})'**
  String syncFailedItemsTitle(int count);

  /// No description provided for @syncFailedItemsSubtitle.
  ///
  /// In en, this message translates to:
  /// **'These changes could not be synced automatically. Retry or discard them to clear the queue.'**
  String get syncFailedItemsSubtitle;

  /// No description provided for @syncEntityDeck.
  ///
  /// In en, this message translates to:
  /// **'Deck'**
  String get syncEntityDeck;

  /// No description provided for @syncEntityFlashcard.
  ///
  /// In en, this message translates to:
  /// **'Flashcard'**
  String get syncEntityFlashcard;

  /// No description provided for @syncOpCreate.
  ///
  /// In en, this message translates to:
  /// **'Create'**
  String get syncOpCreate;

  /// No description provided for @syncOpUpdate.
  ///
  /// In en, this message translates to:
  /// **'Update'**
  String get syncOpUpdate;

  /// No description provided for @syncOpDelete.
  ///
  /// In en, this message translates to:
  /// **'Delete'**
  String get syncOpDelete;

  /// No description provided for @syncUnknownError.
  ///
  /// In en, this message translates to:
  /// **'Sync failed with an unknown error'**
  String get syncUnknownError;

  /// No description provided for @syncRetryAttempts.
  ///
  /// In en, this message translates to:
  /// **'Attempts: {count}'**
  String syncRetryAttempts(int count);

  /// No description provided for @discard.
  ///
  /// In en, this message translates to:
  /// **'Discard'**
  String get discard;

  /// No description provided for @syncLastErrorLabel.
  ///
  /// In en, this message translates to:
  /// **'Last sync error: {error}'**
  String syncLastErrorLabel(String error);

  /// No description provided for @practiceMode.
  ///
  /// In en, this message translates to:
  /// **'Practice Mode'**
  String get practiceMode;

  /// No description provided for @practiceModeNotice.
  ///
  /// In en, this message translates to:
  /// **'Practice only — does not affect your FSRS schedule'**
  String get practiceModeNotice;

  /// No description provided for @practiceAnyway.
  ///
  /// In en, this message translates to:
  /// **'Practice anyway'**
  String get practiceAnyway;

  /// No description provided for @allCaughtUpTitle.
  ///
  /// In en, this message translates to:
  /// **'All caught up for today!'**
  String get allCaughtUpTitle;

  /// No description provided for @allCaughtUpSubtitle.
  ///
  /// In en, this message translates to:
  /// **'No cards are due right now. You can rest or practice without changing your schedule.'**
  String get allCaughtUpSubtitle;

  /// No description provided for @notEnoughChoicesHint.
  ///
  /// In en, this message translates to:
  /// **'Not enough distinct cards for multiple choice — tap to reveal answer'**
  String get notEnoughChoicesHint;

  /// No description provided for @keyboardShortcutsHint.
  ///
  /// In en, this message translates to:
  /// **'Shortcuts: Space flip · 1-4 rate · R speak'**
  String get keyboardShortcutsHint;

  /// No description provided for @practiceMissedCharacters.
  ///
  /// In en, this message translates to:
  /// **'Practice missed characters ({count})'**
  String practiceMissedCharacters(int count);

  /// No description provided for @writingDrillComplete.
  ///
  /// In en, this message translates to:
  /// **'Drill complete!'**
  String get writingDrillComplete;

  /// No description provided for @reviewForecastTitle.
  ///
  /// In en, this message translates to:
  /// **'7-Day Review Forecast'**
  String get reviewForecastTitle;

  /// No description provided for @overdueCountLabel.
  ///
  /// In en, this message translates to:
  /// **'{count} overdue'**
  String overdueCountLabel(int count);

  /// No description provided for @unscheduledCountLabel.
  ///
  /// In en, this message translates to:
  /// **'{count} new'**
  String unscheduledCountLabel(int count);

  /// No description provided for @webStatsUnavailableNotice.
  ///
  /// In en, this message translates to:
  /// **'Study session history and weekly charts are currently stored locally on Android/Windows and are not yet synced on Web.'**
  String get webStatsUnavailableNotice;

  /// No description provided for @saveToDeck.
  ///
  /// In en, this message translates to:
  /// **'Save to Deck'**
  String get saveToDeck;

  /// No description provided for @chooseDeckToSave.
  ///
  /// In en, this message translates to:
  /// **'Choose a deck'**
  String get chooseDeckToSave;

  /// No description provided for @noDecksAvailable.
  ///
  /// In en, this message translates to:
  /// **'Create a deck first to save flashcards'**
  String get noDecksAvailable;

  /// No description provided for @leechesFilter.
  ///
  /// In en, this message translates to:
  /// **'Difficult ({count})'**
  String leechesFilter(int count);

  /// No description provided for @leechBadge.
  ///
  /// In en, this message translates to:
  /// **'Difficult'**
  String get leechBadge;

  /// No description provided for @desiredRetention.
  ///
  /// In en, this message translates to:
  /// **'Target Retention'**
  String get desiredRetention;

  /// No description provided for @desiredRetentionDesc.
  ///
  /// In en, this message translates to:
  /// **'Higher retention schedules more frequent reviews; lower retention gives longer intervals (default 90%).'**
  String get desiredRetentionDesc;

  /// No description provided for @desiredRetentionValue.
  ///
  /// In en, this message translates to:
  /// **'{percent}%'**
  String desiredRetentionValue(int percent);

  /// No description provided for @webStatsSyncFallbackNotice.
  ///
  /// In en, this message translates to:
  /// **'Sign in to record and view cloud-synced study analytics on Web.'**
  String get webStatsSyncFallbackNotice;
}

class _AppLocalizationsDelegate
    extends LocalizationsDelegate<AppLocalizations> {
  const _AppLocalizationsDelegate();

  @override
  Future<AppLocalizations> load(Locale locale) {
    return SynchronousFuture<AppLocalizations>(lookupAppLocalizations(locale));
  }

  @override
  bool isSupported(Locale locale) =>
      <String>['en', 'vi'].contains(locale.languageCode);

  @override
  bool shouldReload(_AppLocalizationsDelegate old) => false;
}

AppLocalizations lookupAppLocalizations(Locale locale) {
  // Lookup logic when only language code is specified.
  switch (locale.languageCode) {
    case 'en':
      return AppLocalizationsEn();
    case 'vi':
      return AppLocalizationsVi();
  }

  throw FlutterError(
      'AppLocalizations.delegate failed to load unsupported locale "$locale". This is likely '
      'an issue with the localizations generation tool. Please file an issue '
      'on GitHub with a reproducible sample app and the gen-l10n configuration '
      'that was used.');
}
