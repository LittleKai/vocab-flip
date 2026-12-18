import json
import os

base_path = r"D:\Dev\NodeJS\alpha-studio\tools\vocabflip\.claude\skills\vocabflip-docx-deck-builder\tmp"
all_cards = []

for i in range(4):
    file_path = os.path.join(base_path, f"n3_kanji_chunk_{i}_out.json")
    if os.path.exists(file_path):
        with open(file_path, 'r', encoding='utf-8') as f:
            cards = json.load(f)
            # Ensure tags are correct
            for card in cards:
                if 'tags' not in card:
                    card['tags'] = ["jlpt-n3", "kanji"]
            all_cards.extend(cards)

deck_data = {
  "decks": [
    {
      "name": "Chữ Hán tiếng Nhật JLPT N3 tổng hợp",
      "description": "Tổng hợp toàn bộ chữ Hán trung cấp cấp độ JLPT N3 kèm âm đọc Onyomi/Kunyomi, âm Hán Việt, giải nghĩa chi tiết và câu ví dụ ứng dụng.",
      "source_language": "ja",
      "target_language": "vi",
      "category": "kanji",
      "tags": ["jlpt-n3", "kanji", "japanese"],
      "image_path": "",
      "cards": all_cards
    }
  ]
}

final_path = os.path.join(base_path, "jlpt_n3_kanji_consolidated.json")
with open(final_path, 'w', encoding='utf-8') as f:
    json.dump(deck_data, f, ensure_ascii=False, indent=2)

print(f"Merged {len(all_cards)} kanji cards into {final_path}")
