import json
import re

def parse_file(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        lines = [line.strip() for line in f if line.strip()]
        
    words = []
    current_tag = "other"
    
    i = 0
    while i < len(lines):
        line = lines[i]
        if line.startswith("I."):
            current_tag = "noun"
            i += 4
            continue
        elif line.startswith("II."):
            current_tag = "verb"
            i += 4
            continue
        elif line.startswith("III."):
            current_tag = "adj-i"
            i += 4
            continue
        elif line.startswith("IV."):
            current_tag = "adj-na"
            i += 4
            continue
        elif line.startswith("V."):
            current_tag = "other"
            i += 4
            continue
        elif line.startswith("> >") or line.startswith("TIPS") or line.startswith("Tải tài liệu"):
            i += 1
            continue
            
        if i + 2 < len(lines):
            hiragana = lines[i]
            kanji = lines[i+1]
            meaning = lines[i+2]
            
            # Skip headers if they appear again
            if hiragana == "Hiragana" and kanji == "Kanji":
                i += 3
                continue
                
            front = kanji if kanji and kanji != "–" and kanji != " " else hiragana
            front_phonetic = hiragana if front != hiragana else ""
            
            words.append({
                "front": front,
                "front_phonetic": front_phonetic,
                "back": meaning,
                "tag": current_tag
            })
            i += 3
        else:
            break
            
    return words

words = parse_file(".claude/skills/vocabflip-docx-deck-builder/references/n4_source.txt")

# Split into chunks of 60 words
chunk_size = 60
chunks = [words[i:i + chunk_size] for i in range(0, len(words), chunk_size)]

for idx, chunk in enumerate(chunks):
    with open(f".claude/skills/vocabflip-docx-deck-builder/tmp/chunk_{idx}.json", 'w', encoding='utf-8') as f:
        json.dump(chunk, f, ensure_ascii=False, indent=2)

print(f"Total words: {len(words)}")
print(f"Total chunks: {len(chunks)}")
