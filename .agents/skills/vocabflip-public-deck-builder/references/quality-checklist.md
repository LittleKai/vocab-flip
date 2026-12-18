# Quality Checklist

Use this checklist before presenting a deck as publish-ready.

## Source Selection

- Prefer authoritative or widely used sources:
  - English: Cambridge, Oxford, Merriam-Webster, Wiktionary, CEFR lists, TOEIC/IELTS/TOEFL official-style lists.
  - Japanese: Jisho, JMdict, official JLPT-aligned lists when available.
  - Chinese: MDBG, CC-CEDICT, official HSK lists when available.
  - Vietnamese: VDict-style dictionaries, Vietnamese dictionaries, reputable bilingual sources.
- Use at least two sources for pronunciation or meaning when a word is ambiguous.
- Do not copy copyrighted dictionary definitions verbatim. Write concise original meanings.

## Meaning Verification

For every card:

- Confirm the main meaning matches the deck level and topic.
- Prefer one primary meaning; add secondary meaning in `notes` only if learners need it.
- Avoid overly broad translations such as "làm" or "thing" when a clearer meaning exists.
- Check part of speech when it affects translation.
- Check false friends, homographs, kanji variants, measure words, and register.

## Pronunciation Verification

- English: IPA must match the selected dialect if specified. If not specified, use common American pronunciation.
- Japanese: kana reading must match the written form and meaning. Watch jukugo, okurigana, and multiple readings.
- Chinese: pinyin must include correct tones. Watch neutral tone, tone sandhi, and heteronyms.
- Vietnamese: keep all diacritics. If pronunciation is the target, verify tone marks carefully.

## Deck-Level Checks

- No duplicate `front` entries unless meanings are genuinely different and notes explain the difference.
- No empty `front`, `back`, or malformed `examples`.
- Tags are consistent across cards.
- Card count matches the promised deck scope.
- Category is valid for the source language.
- `source_language` and `target_language` are supported by the app.
- The deck title clearly communicates language, level/topic, and target audience.

## Public Readiness

Before final output:

1. Parse the JSON with a strict JSON parser.
2. Compare the structure with `references/deck-import-format.md`.
3. If possible, run the app's existing import path or a small validation script.
4. Spot-check at least 10 percent of cards, with a minimum of 15 cards for decks above 60 cards.
5. Report unresolved uncertainties explicitly.

If a source cannot be checked because network access is unavailable, say so and mark the deck as draft, not publish-ready.
