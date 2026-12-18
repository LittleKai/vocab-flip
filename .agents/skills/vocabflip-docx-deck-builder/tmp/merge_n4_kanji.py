import json
import os

base_path = r"D:\Dev\NodeJS\alpha-studio\tools\vocabflip\.claude\skills\vocabflip-docx-deck-builder\tmp"
all_cards = []

for i in range(3):
    file_path = os.path.join(base_path, f"n4_kanji_chunk_{i}_out.json")
    if os.path.exists(file_path):
        with open(file_path, 'r', encoding='utf-8') as f:
            cards = json.load(f)
            # Ensure tags are correct
            for card in cards:
                if 'tags' not in card:
                    card['tags'] = ["jlpt-n4", "kanji"]
            all_cards.extend(cards)

deck_data = {
  "decks": [
    {
      "name": "Chữ Hán tiếng Nhật JLPT N4 tổng hợp",
      "description": "Tổng hợp toàn bộ chữ Hán cấp độ JLPT N4 kèm âm đọc Onyomi/Kunyomi, âm Hán Việt, giải nghĩa chi tiết và câu ví dụ ứng dụng.",
      "source_language": "ja",
      "target_language": "vi",
      "category": "kanji",
      "tags": ["jlpt-n4", "kanji", "japanese"],
      "image_path": "",
      "cards": all_cards
    }
  ]
}

final_path = os.path.join(base_path, "jlpt_n4_kanji_consolidated.json")
with open(final_path, 'w', encoding='utf-8') as f:
    json.dump(deck_data, f, ensure_ascii=False, indent=2)

print(f"Merged {len(all_cards)} kanji cards into {final_path}")
