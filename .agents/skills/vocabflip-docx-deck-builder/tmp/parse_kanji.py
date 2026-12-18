import json
import os

filepath = r"D:\Dev\NodeJS\alpha-studio\tools\vocabflip\.claude\skills\vocabflip-docx-deck-builder\references\kanji_n5_source.txt"
with open(filepath, 'r', encoding='utf-8') as f:
    lines = [line.strip() for line in f.readlines()]

# Skip header lines until we find "1"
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
        
    idx_str = lines[i]
    kanji = lines[i+1]
    romaji_on = lines[i+2]
    kana_on = lines[i+3]
    # line i+4 is empty
    romaji_kun = lines[i+5]
    kana_kun = lines[i+6]
    # line i+7 is empty
    meaning = lines[i+8]
    
    # Combine phonetic
    phonetic = []
    if kana_on:
        phonetic.append(kana_on)
    if kana_kun:
        phonetic.append(kana_kun)
    front_phonetic = " / ".join(phonetic)
    
    entries.append({
        "front": kanji,
        "front_phonetic": front_phonetic,
        "back": meaning,
        "tags": ["jlpt-n5", "kanji"]
    })
    
    i += 9

# Save in 2 chunks
chunk_size = 40
chunks = [entries[i:i + chunk_size] for i in range(0, len(entries), chunk_size)]

out_dir = r"D:\Dev\NodeJS\alpha-studio\tools\vocabflip\.claude\skills\vocabflip-docx-deck-builder\tmp"
for idx, chunk in enumerate(chunks):
    with open(os.path.join(out_dir, f"kanji_chunk_{idx}.json"), 'w', encoding='utf-8') as f:
        json.dump(chunk, f, ensure_ascii=False, indent=2)

print(f"Total kanji parsed: {len(entries)}")
