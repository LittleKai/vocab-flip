import json
import os

base_path = r"D:\Dev\NodeJS\alpha-studio\tools\vocabflip\.claude\skills\vocabflip-docx-deck-builder\tmp"
all_cards = []

for i in range(8):
    file_path = os.path.join(base_path, f"chunk_{i}_out.json")
    if os.path.exists(file_path):
        with open(file_path, 'r', encoding='utf-8') as f:
            cards = json.load(f)
            # Some chunks might have added tags, ensure format is ok
            for card in cards:
                if 'tag' in card:
                    if 'tags' not in card:
                        card['tags'] = ['jlpt-n4', card['tag']]
                    del card['tag']
            all_cards.extend(cards)
            
deck_data = {
  "decks": [
    {
      "name": "Từ vựng tiếng Nhật JLPT N4 tổng hợp",
      "description": "Tổng hợp từ vựng tiếng Nhật trình độ JLPT N4 đầy đủ danh từ, động từ, tính từ, trạng từ... kèm chữ Hán, Hiragana đọc phát âm, giải nghĩa tiếng Việt chuẩn xác và ví dụ minh họa.",
      "source_language": "ja",
      "target_language": "vi",
      "category": "vocabulary",
      "tags": ["jlpt-n4", "vocabulary", "japanese"],
      "image_path": "",
      "cards": all_cards
    }
  ]
}

final_path = os.path.join(base_path, "jlpt_n4_consolidated.json")
with open(final_path, 'w', encoding='utf-8') as f:
    json.dump(deck_data, f, ensure_ascii=False, indent=2)

print(f"Merged {len(all_cards)} cards into {final_path}")
