---
name: vocabflip-public-deck-builder
description: Create, expand, audit, and prepare public-library vocabulary deck files for the VocabFlip Flutter app. Use when the user asks Opencode/Codex to generate common learning decks, starter decks, exam decks, phrase decks, or publish-ready flashcard collections for English, Vietnamese, Japanese, or Chinese, especially when pronunciation, phonetics, meanings, examples, suitable deck/card images, import JSON, or public deck quality checks are required.
---

# VocabFlip Public Deck Builder

## Purpose

Create publish-ready VocabFlip vocabulary decks that are useful to learners, importable by the app, and verified for meaning and pronunciation accuracy before the user publishes them.

## Required Project Context

Before creating or editing deck files, read the current app context:

- `CLAUDE.md`
- `.claude/PROJECT_SUMMARY.md`
- `lib/data/models/deck.dart`
- `lib/data/models/flashcard.dart`
- `lib/data/models/category.dart`
- `lib/core/constants/supported_languages.dart`
- `lib/data/repositories/deck_repository.dart`

Use CodeGraph first if `.codegraph/` exists.

## Workflow

1. Clarify the target deck only when the request is ambiguous.
   If the user gives a language, level, topic, and target audience, proceed directly.
2. Choose a supported language pair from `supported_languages.dart`.
3. Choose a valid category from `Category.predefined`.
4. Plan the deck scope before writing cards:
   - **Mandatory Card Count**: The generated deck MUST contain the exact number of cards specified in the user's prompt (e.g. if the prompt asks for 100 cards, generate exactly 100 cards; if 80 cards, generate exactly 80). Do not truncate, approximate, or exceed this number.
   - If the prompt does not specify a card count, plan within these guidelines:
     - Standard topic deck: 80-150 cards.
     - Exam/level deck: 100-250 cards, split into multiple decks if it becomes too broad.
     - Phrase deck: 60-120 cards.
5. Create cards in batches by subtopic so the deck is balanced.
6. For public library presentation, only the Deck Cover needs an image. Do NOT scrape or search for images automatically. Instead, provide a clean search query (e.g. for Google Images) to the user for the cover image. Flashcards should be text-only (no card images needed).
7. Once the user replies with the cover image URL, insert it into the deck JSON in `image_path`.
8. Save the deck as import JSON.
9. If you have terminal execution capabilities (e.g. in Claude Code/Codex), **proactively run** the script `tools/upload_deck.py` using your command execution tools:
   `D:\Dev\conda-envs\py312\python.exe tools/upload_deck.py -d <deck_json_path>`
   Otherwise, instruct the user to run it manually.
10. Report the final deck path, card count, language pair, and verification summary.




## Deck Standards

The deck must have:
- `name`: Must be written in Vietnamese (e.g., "Từ vựng tiếng Anh giao tiếp hàng ngày A1/A2" instead of "English Daily Life A1/A2").
- `description`: A clear, friendly description in Vietnamese.

Each card must have:

- `front`: source word, phrase, kanji/kana, hanzi, or expression.
- `front_phonetic`: pronunciation when available.
- `back`: concise target-language meaning.
- `examples`: one natural example sentence when useful.
- `tags`: 1-4 lowercase tags such as `daily`, `food`, `jlpt-n5`, `hsk-1`, `toeic`.

Do not pad a deck with near-duplicates just to hit a count. Prefer fewer verified cards over many weak cards.

## Language Rules

- English: use IPA or a clear dictionary phonetic in `front_phonetic`.
- Vietnamese: use Vietnamese spelling with diacritics in `front`; `front_phonetic` is optional unless the deck teaches pronunciation.
- Japanese: put the vocabulary item in `front`; use kana reading in `front_phonetic`.
- Chinese: put simplified Chinese in `front`; use pinyin with tone marks in `front_phonetic`.

For Vietnamese target decks, write `back` in natural Vietnamese, not literal word-by-word translations.

## Image Downloading, Resizing & Uploading

For downloading, resizing, and uploading of the deck with user-provided image URLs or local files, use the helper script:
[upload_deck.py](file:///d:/Dev/NodeJS/alpha-studio/tools/vocabflip/tools/upload_deck.py)

**Execution command:**
```bash
# Configure PUBLISHER_EMAIL and PUBLISHER_PASSWORD in your .env file first, then run:
D:\Dev\conda-envs\py312\python.exe tools/upload_deck.py -d <deck_json_path>

# Alternatively, pass credentials inline:
D:\Dev\conda-envs\py312\python.exe tools/upload_deck.py -d <deck_json_path> -e <user_email> -p <user_password>
```

This script will:
- Read credentials from `.env` or arguments.
- Login via `/auth/login` to obtain the JWT bearer token.
- Identify the external cover image URL or local file path in the JSON (field `image_path`).
- Download the remote cover image to the `tmp` directory inside the skill folder (`.claude/skills/vocabflip-public-deck-builder/tmp`).
- **Auto-resize**: Automatically resize the cover image using the PIL library before upload to maintain aspect ratio and optimize storage (resizes the **deck cover to a maximum of 200px width**).
- Upload it to Backblaze B2 using the backend presign API.
- Update the `image_path` field in the JSON with the public B2 URL.
- Publish the deck to the Public Library.
- **On Success**: Automatically delete the temporary downloaded image and the source JSON file from the `tmp` directory.



## References

Read these only when needed:

- `references/deck-import-format.md`: exact VocabFlip import JSON shape and field rules.
- `references/quality-checklist.md`: verification process for meanings, pronunciations, duplicates, and public-library readiness.
- `references/deck-planning.md`: suggested public deck families by language, level, and topic.

## Output Requirements

When finished, provide:

- File path of the deck JSON.
- Number of cards created.
- Source and target language codes.
- Category ID and tags.
- Image coverage and image source/license notes when images are used.
- Verification sources or method used.
- Any cards left uncertain, if any. Do not hide uncertainty.
