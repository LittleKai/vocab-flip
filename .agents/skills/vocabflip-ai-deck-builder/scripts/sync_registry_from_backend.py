import os
import sys
import json
import requests

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
SKILL_ROOT = os.path.abspath(os.path.join(SCRIPT_DIR, ".."))
PROJECT_ROOT = os.path.abspath(os.path.join(SKILL_ROOT, "..", "..", ".."))
sys.path.insert(0, SCRIPT_DIR)
sys.path.insert(0, os.path.join(PROJECT_ROOT, "tools"))

from manage_registry import load_registry, save_registry, update_markdown_catalog

API_BASE = "https://alpha-studio-backend.fly.dev/api"

def main():
    registry = load_registry()
    res = requests.get(f"{API_BASE}/vocab/public-decks?limit=100")
    if res.status_code != 200:
        print("[!] Không thể lấy danh sách deck từ backend")
        return
        
    backend_decks = res.json().get('data', [])
    backend_map = {d.get('name').strip(): d for d in backend_decks}
    
    for d in registry.get('decks', []):
        name = d.get('name', '').strip()
        if name in backend_map:
            b_deck = backend_map[name]
            b_id = b_deck.get('id')
            d['id'] = b_id
            d['short_id'] = b_id
            d['card_count'] = b_deck.get('card_count', 0)
            if b_deck.get('image_url'):
                d['image_url'] = b_deck.get('image_url')
                
            # fetch flashcards to update cards_sample
            fc_res = requests.get(f"{API_BASE}/vocab/public-decks/{b_id}/flashcards")
            if fc_res.status_code == 200:
                cards = fc_res.json().get('data', [])
                front_words = [c.get('front', '').strip() for c in cards if c.get('front')]
                d['cards_sample'] = front_words
                d['card_count'] = len(front_words)

    save_registry(registry)
    update_markdown_catalog(registry)
    print("[🎉] Registry synced flawlessly with live Backend API!")

if __name__ == "__main__":
    main()
