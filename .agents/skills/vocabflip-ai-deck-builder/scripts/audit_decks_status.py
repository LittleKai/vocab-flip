import json
import os

REGISTRY_PATH = os.path.join('.claude', 'skills', 'vocabflip-ai-deck-builder', 'references', 'deck-registry.json')

with open(REGISTRY_PATH, 'r', encoding='utf-8') as f:
    reg = json.load(f)

print(f"Total decks in registry: {len(reg.get('decks', []))}")
print("-" * 80)
needs_cards = []
needs_cover = []

for idx, d in enumerate(reg.get('decks', []), 1):
    name = d.get('name')
    count = d.get('card_count', len(d.get('cards_sample', [])))
    lang = d.get('source_language')
    cover = d.get('image_url')
    has_cover = bool(cover and str(cover).strip().startswith('http'))
    
    flag_cards = "LE_80 (NEEDS EXPANSION)" if count <= 80 else "OK (>80)"
    flag_cover = "HAS COVER" if has_cover else "NO COVER (NEEDS IMAGE)"
    
    if count <= 80:
        needs_cards.append((idx, name, count, lang))
    if not has_cover:
        needs_cover.append((idx, name, cover, lang))
        
    print(f"{idx:2d}. [{count:3d} cards - {flag_cards:<23}] [{flag_cover:<22}] {name} ({lang})")

print("-" * 80)
print(f"Total decks with <= 80 cards: {len(needs_cards)}")
print(f"Total decks without cover: {len(needs_cover)}")
