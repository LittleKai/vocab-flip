import json
import os

base_path = r"D:\Dev\NodeJS\alpha-studio\tools\vocabflip\.claude\skills\vocabflip-docx-deck-builder\tmp"
all_cards = []

for i in range(2):
    file_path = os.path.join(base_path, f"kanji_chunk_{i}_out.json")
    if os.path.exists(file_path):
        with open(file_path, 'r', encoding='utf-8') as f:
            cards = json.load(f)
            # Normalize tags just in case
            for card in cards:
                if 'tags' not in card:
                    card['tags'] = ['jlpt-n5', 'kanji']
            all_cards.extend(cards)

deck_data = {
  "decks": [
    {
      "name": "Chữ Hán tiếng Nhật JLPT N5 tổng hợp",
      "description": "Tuyển tập chữ Hán cấp độ JLPT N5 căn bản nhất dành cho người mới bắt đầu, kèm âm Onyomi/Kunyomi, âm Hán Việt, nghĩa tiếng Việt và ví dụ từ ghép thực tế.",
      "source_language": "ja",
      "target_language": "vi",
      "category": "kanji",
      "tags": ["jlpt-n5", "kanji", "japanese"],
      "image_path": "",
      "cards": all_cards
    }
  ]
}

final_path = os.path.join(base_path, "jlpt_n5_kanji_consolidated.json")
with open(final_path, 'w', encoding='utf-8') as f:
    json.dump(deck_data, f, ensure_ascii=False, indent=2)

print(f"Merged {len(all_cards)} kanji cards into {final_path}")
