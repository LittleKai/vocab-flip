---
name: vocabflip-docx-deck-builder
description: Analyze vocabulary and kanji text files in references/ (extracted from docx files) and generate high-quality, publish-ready Japanese-Vietnamese JLPT N5/N4/N3 decks for the VocabFlip app. The skill supports batch-by-batch processing to prevent AI model token overload, combining multiple chunks into a single consolidated deck before uploading using upload_deck.py.
---

# VocabFlip Docx Deck Builder

## Purpose

Read, process, and convert Japanese vocabulary and kanji entries from the text source files in `references/` into structured, import-ready VocabFlip decks. Ensure high-quality Vietnamese definitions, correct Kana readings, and accurate contextual examples.

## Required Project Context

Before generating deck files, familiarize yourself with:

- `CLAUDE.md`
- `.claude/PROJECT_SUMMARY.md`
- `lib/data/models/deck.dart`
- `lib/data/models/flashcard.dart`
- `lib/core/constants/supported_languages.dart`
- `tools/upload_deck.py`
- Sibling references for format details:
  - [deck-import-format.md](file:///d:/Dev/NodeJS/alpha-studio/tools/vocabflip/.claude/skills/vocabflip-public-deck-builder/references/deck-import-format.md)
  - [quality-checklist.md](file:///d:/Dev/NodeJS/alpha-studio/tools/vocabflip/.claude/skills/vocabflip-public-deck-builder/references/quality-checklist.md)

## Available Source Files

The source text files extracted from the Word documents are located in the `references/` directory:
- [n5_source.txt](file:///d:/Dev/NodeJS/alpha-studio/tools/vocabflip/.claude/skills/vocabflip-docx-deck-builder/references/n5_source.txt) (Japanese N5 vocabulary)
- [n4_source.txt](file:///d:/Dev/NodeJS/alpha-studio/tools/vocabflip/.claude/skills/vocabflip-docx-deck-builder/references/n4_source.txt) (Japanese N4 vocabulary)
- [kanji_n5_source.txt](file:///d:/Dev/NodeJS/alpha-studio/tools/vocabflip/.claude/skills/vocabflip-docx-deck-builder/references/kanji_n5_source.txt) (Japanese N5 Kanji)
- [kanji_n4_source.txt](file:///d:/Dev/NodeJS/alpha-studio/tools/vocabflip/.claude/skills/vocabflip-docx-deck-builder/references/kanji_n4_source.txt) (Japanese N4 Kanji)
- [kanji_n3_source.txt](file:///d:/Dev/NodeJS/alpha-studio/tools/vocabflip/.claude/skills/vocabflip-docx-deck-builder/references/kanji_n3_source.txt) (Japanese N3 Kanji)

## Workflow

1. **Identify the Target Source File**: Determine which file the user wants to process.
2. **Setup the Consolidated Deck Profile**:
   - Do NOT split the vocabulary items into multiple separate decks. Combine all items from all sections of the file into a single consolidated deck.
   - Name the deck appropriately in Vietnamese, matching the source:
     - `n5_source.txt` -> "Từ vựng tiếng Nhật JLPT N5 tổng hợp"
     - `n4_source.txt` -> "Từ vựng tiếng Nhật JLPT N4 tổng hợp"
     - `kanji_n5_source.txt` -> "Chữ Hán tiếng Nhật JLPT N5 tổng hợp"
     - `kanji_n4_source.txt` -> "Chữ Hán tiếng Nhật JLPT N4 tổng hợp"
     - `kanji_n3_source.txt` -> "Chữ Hán tiếng Nhật JLPT N3 tổng hợp"
   - Use correct tag corresponding to the level (e.g. `jlpt-n5`, `jlpt-n4`, or `jlpt-n3`).

3. **Batch-by-Batch Generation (Prevent Token Overload)**:
   - Since the source files contain hundreds of entries, processing the entire file in a single LLM prompt will trigger token limits, truncations, or quality degradation.
   - **MUST process the file in batches** of 50-80 words per prompt.
   - For each batch, generate the raw JSON flashcard list.
   - Keep a local progress check of which entries/lines are already processed.
   - Accumulate the flashcards step-by-step.
   - Finally, merge all batches into a single deck JSON wrapper structure.

4. **Format Card Fields**:
   - `front`: The Kanji representation if available. If it's a Katakana word or has no Kanji in the source, put the Kana directly.
   - `front_phonetic`: The Hiragana reading (pinyin for Chinese, IPA for English if applicable, but for these Japanese sources, it is Hiragana).
   - `back`: The natural Vietnamese meaning from the source file.
   - `examples`: Provide a natural Japanese example sentence using the word, along with its Vietnamese translation.
   - `tags`: Always include the level tag (e.g., `jlpt-n5`), plus the category tag: `noun`, `verb`, `adj-i`, `adj-na`, `kanji`, or `other`.

5. **Select Cover Image**:
   - Suggest a clean query for a cover image (e.g., related to Japanese learning, Tokyo, Mount Fuji, or general education).
   - Once the user provides the cover image URL or path, write it to `image_path` in the JSON.

6. **Save and Upload**:
   - Save the finalized consolidated deck JSON in the `tmp/` folder.
   - Run the upload script:
     `D:\Dev\conda-envs\py312\python.exe tools/upload_deck.py -d .claude/skills/vocabflip-docx-deck-builder/tmp/<deck_filename>.json`

## Formatting Reference

Ensure the final JSON matches:
```json
{
  "decks": [
    {
      "name": "Từ vựng tiếng Nhật JLPT N5 tổng hợp",
      "description": "Toàn bộ từ vựng tiếng Nhật cấp độ JLPT N5 đầy đủ danh từ, động từ, tính từ và các loại từ khác.",
      "source_language": "ja",
      "target_language": "vi",
      "category": "vocabulary",
      "tags": ["jlpt-n5"],
      "image_path": "https://example.com/cover.jpg",
      "cards": [
        {
          "front": "会う",
          "front_phonetic": "あう",
          "back": "Gặp mặt",
          "examples": ["駅で友達に会います。 (Tôi gặp bạn bè ở nhà ga.)"],
          "tags": ["jlpt-n5", "verb"]
        }
      ]
    }
  ]
}
```

## Output Requirements

When execution is complete, report:
- Path of the generated JSON file.
- The source file processed.
- Total number of cards created.
- Command executed for upload.
