# VocabFlip Deck Import Format

Use this format for deck files that should import through `DeckRepository.importDeck`.

```json
{
  "version": "1.0",
  "exported_at": "2026-06-12T00:00:00.000Z",
  "decks": [
    {
      "name": "English Daily Life A1",
      "description": "Common A1 daily-life vocabulary for Vietnamese learners.",
      "source_language": "en",
      "target_language": "vi",
      "show_back_first": false,
      "front_fields": ["word", "phonetic"],
      "back_fields": ["meaning", "example", "notes"],
      "image_display_mode": "both",
      "image_path": "assets/decks/english-daily-life-a1/cover.jpg",
      "auto_play_tts_on_flip": true,
      "category": "daily",
      "tags": ["english", "a1", "daily"],
      "cards": [
        {
          "front": "breakfast",
          "front_phonetic": "/ˈbrekfəst/",
          "back": "bữa ăn sáng",
          "examples": ["I usually have breakfast at seven."],
          "notes": "Noun.",
          "front_image_url": "assets/decks/english-daily-life-a1/breakfast.jpg",
          "share_image": true,
          "tags": ["daily", "food"]
        }
      ]
    }
  ]
}
```

## Required Fields

Top level:

- `version`: use `"1.0"`.
- `exported_at`: ISO-8601 timestamp.
- `decks`: array with at least one deck.

Deck:

- `name`: clear public-library title.
- `description`: include audience, level, and scope.
- `source_language`: one of `en`, `vi`, `ja`, `zh`.
- `target_language`: one of the supported pair targets in `supported_languages.dart`.
- `front_fields`: normally `["word", "phonetic"]`.
- `back_fields`: normally `["meaning", "example", "notes"]`.
- `image_display_mode`: use `"none"` unless real image assets exist; use `"both"` for ordinary illustrated cards.
- `image_path`: optional deck cover image path or URL.
- `auto_play_tts_on_flip`: normally `true`.
- `category`: valid `Category.predefined` ID.
- `tags`: concise lowercase tags.
- `cards`: card list.

Card:

- `front`: required.
- `front_phonetic`: recommended for English, Japanese, and Chinese.
- `back`: required.
- `examples`: array of zero or more example sentences; prefer one.
- `notes`: optional short usage note.
- `image_url`: optional legacy image field; prefer `front_image_url`.
- `front_image_url`: optional image for the front side.
- `back_image_url`: optional image for the back side.
- `share_image`: use `true` unless using side-specific images.
- `tags`: optional array.

## IDs

Omit `id` values for one-off import files so the app can generate UUIDs. Use stable IDs only for deterministic seeded data where collisions are intentionally managed.

## Categories

Universal: `travel`, `business`, `daily`, `academic`, `slang`, `other`.

English only: `toeic`, `ielts`, `toefl`.

Japanese only: `jlpt`, `jlpt_n5`, `jlpt_n4`, `jlpt_n3`, `jlpt_n2`, `jlpt_n1`.

Chinese only: `hsk`, `hsk_1`, `hsk_2`, `hsk_3`, `hsk_4`, `hsk_5`, `hsk_6`.

## Supported Language Pairs

- `en` -> `vi`, `ja`, `zh`
- `vi` -> `en`, `ja`, `zh`
- `ja` -> `vi`, `en`
- `zh` -> `vi`, `en`

Do not invent unsupported pairs without changing app code.

## Image Paths

Use local relative asset paths for generated/import bundles, or verified HTTPS URLs when the app can fetch them. Prefer `front_image_url` for card images and `image_path` for deck covers. Keep `image_display_mode` as `"none"` for text-only decks.
