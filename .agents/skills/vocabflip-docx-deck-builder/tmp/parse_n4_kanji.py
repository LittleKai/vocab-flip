import json
import os

filepath = r"D:\Dev\NodeJS\alpha-studio\tools\vocabflip\.claude\skills\vocabflip-docx-deck-builder\references\kanji_n4_source.txt"
with open(filepath, 'r', encoding='utf-8') as f:
    lines = [line.strip() for line in f.readlines()]

start_idx = 0
for i, line in enumerate(lines):
    if line == "1":
        start_idx = i
        break

entries = []
i = start_idx
while i < len(lines):
    if not lines[i].isdigit():
        i += 1
        continue
    
    if i + 4 < len(lines):
        kanji = lines[i+1]
        onyomi = lines[i+2]
        kunyomi = lines[i+3]
        meaning = lines[i+4]
        
        phonetic = []
        if onyomi and onyomi != "–" and onyomi != "－":
            phonetic.append(onyomi)
        if kunyomi and kunyomi != "–" and kunyomi != "－":
            phonetic.append(kunyomi)
        front_phonetic = " / ".join(phonetic)
        
        entries.append({
            "front": kanji,
            "front_phonetic": front_phonetic,
            "back": meaning,
            "tags": ["jlpt-n4", "kanji"]
        })
        i += 5
    else:
        break

chunk_size = 61
chunks = [entries[i:i + chunk_size] for i in range(0, len(entries), chunk_size)]

out_dir = r"D:\Dev\NodeJS\alpha-studio\tools\vocabflip\.claude\skills\vocabflip-docx-deck-builder\tmp"
for idx, chunk in enumerate(chunks):
    with open(os.path.join(out_dir, f"n4_kanji_chunk_{idx}.json"), 'w', encoding='utf-8') as f:
        json.dump(chunk, f, ensure_ascii=False, indent=2)

print(f"Total kanji parsed: {len(entries)}")
