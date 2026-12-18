import os
import sys
import requests

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
SKILL_ROOT = os.path.abspath(os.path.join(SCRIPT_DIR, ".."))
PROJECT_ROOT = os.path.abspath(os.path.join(SKILL_ROOT, "..", "..", ".."))
sys.path.insert(0, SCRIPT_DIR)
sys.path.insert(0, os.path.join(PROJECT_ROOT, "tools"))

from manage_registry import load_registry, save_registry, update_markdown_catalog
from upload_deck import load_env, login

API_BASE = "https://alpha-studio-backend.fly.dev/api"

FOUR_MORE_MEASURE = [
    ("尊", "zūn", "pho tượng điêu khắc [TÔN]", "艺术馆大厅摆放着一尊高大的大理石维纳斯雕像。 (Sảnh bảo tàng nghệ thuật đặt một pho tượng thần Vệ Nữ bằng đá cẩm thạch.)"),
    ("扇", "shàn", "cánh cửa, ô cửa sổ [PHIẾN]", "他轻轻推开了那一扇雕花木窗，迎接着清晨微风。 (Anh ấy nhẹ nhàng đẩy cánh cửa sổ gỗ chạm hoa đón làn gió sáng sớm.)"),
    ("帖", "tiě", "thang thuốc đông y [THIẾP]", "老中医为受凉风寒的患者开了三帖温补的中药。 (Bác sĩ đông y đã kê 3 thang thuốc bắc ôn bổ cho người bệnh bị nhiễm lạnh.)"),
    ("尾", "wěi", "con cá bơi lội (văn viết) [VĨ]", "清澈见底的荷花池里游动着数尾色彩斑斓的锦鲤。 (Trong đầm sen trong vắt có mấy con cá chép Koi bơi lội tung tăng.)"),
    ("杆", "gǎn", "cây cân đĩa, cây súng [CÁN]", "老秤匠手工制作了一杆精准度极高的小药秤。 (Bác thợ làm cân đã tự tay chế tạo một chiếc cân tiểu ly bốc thuốc chuẩn xác.)")
]

def main():
    env = load_env()
    token, _, _ = login(env.get('PUBLISHER_EMAIL'), env.get('PUBLISHER_PASSWORD'), API_BASE)
    headers = {'Authorization': f'Bearer {token}', 'Content-Type': 'application/json'}
    registry = load_registry()

    deck_id = "E881F443"
    res = requests.get(f"{API_BASE}/vocab/public-decks/{deck_id}/flashcards")
    cards = res.json().get('data', [])
    existing = set(c.get('front', '').strip().lower() for c in cards)
    
    for front, phonetic, back, ex in FOUR_MORE_MEASURE:
        if len(cards) >= 100:
            break
        if front.strip().lower() in existing:
            continue
        existing.add(front.strip().lower())
        cards.append({
            'front': front.strip(),
            'front_phonetic': phonetic.strip(),
            'back': back.strip(),
            'example': ex.strip(),
            'notes': '',
            'tags': [],
            'share_image': True
        })
        
    requests.patch(f"{API_BASE}/vocab/public-decks/{deck_id}", json={'flashcards': cards}, headers=headers)
    print(f"[+] Deck E881F443 reached EXACTLY {len(cards)} cards!")
    for d in registry.get('decks', []):
        if d.get('id') == deck_id:
            d['card_count'] = len(cards)
            d['cards_sample'] = [c.get('front', '').strip() for c in cards]

    save_registry(registry)
    update_markdown_catalog(registry)

if __name__ == "__main__":
    main()
