import json

path = r'D:\Dev\NodeJS\alpha-studio\tools\vocabflip\.claude\skills\vocabflip-public-deck-builder\tmp\chinese_measure_words.json'
with open(path, 'r', encoding='utf-8') as f:
    data = json.load(f)

# Use the extracted pinimg url
data['decks'][0]['image_path'] = 'https://i.pinimg.com/originals/d5/3b/01/d53b014d86a6b6761bf649a0ed813c2b.png'

with open(path, 'w', encoding='utf-8') as f:
    json.dump(data, f, ensure_ascii=False, indent=2)
