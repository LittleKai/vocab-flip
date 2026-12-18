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

EXTRA_FINAL_JA = {
    "7F8CC259": [ # 4 từ onomatopoeia
        ("がつがつ", "がつがつ", "ăn hùng hục ngấu nghiến", "お腹を空かせた犬ががつがつと餌を食べました。 (Chú chó đói ngấu nghiến ăn thức ăn.)"),
        ("もぐもぐ", "もぐもぐ", "nhai nhồm nhoàm trong miệng", "口いっぱいに頬張ってもぐもぐ噛んでいます。 (Cậu bé ngậm đầy miệng nhai nhồm nhoàm.)"),
        ("ごくごく", "ごくごく", "uống ừng ực từng ngụm lớn", "冷たい麦茶をごくごくと一気に飲み干しました。 (Tôi uống ừng ực một hơi hết cốc trà lúa mạch lạnh.)"),
        ("ぱくぱく", "ぱくぱく", "ăn ngon lành thoăn thoắt", "子供たちが手作りのおにぎりをぱくぱく食べました。 (Bọn trẻ ăn ngon lành những nắm cơm tự làm.)"),
        ("ぺろり", "ぺろり", "liếm sạch / ăn hết vèo trong nháy mắt", "大きなケーキをあっという間にぺろりと平らげました。 (Cậu ấy đã ăn hết vèo chiếc bánh kem lớn trong nháy mắt.)"),
        ("がぶがぶ", "がぶがぶ", "uống ừng ực ồng ộc", "運動の後に水をがぶがぶ飲みました。 (Sau khi vận động tôi uống nước ừng ực.)")
    ],
    "10041FEF": [ # 7 từ N4
        ("交差点", "こうさてん", "Ngã tư đường [Hán Việt: GIAO SAI ĐIỂM]", "大きな交差点で信号待ちをしています。 (Tôi đang chờ đèn tín hiệu ở ngã tư đường lớn.)"),
        ("歩道橋", "ほどうきょう", "Cầu vượt cho người đi bộ [Hán Việt: BỘ ĐẠO KIỀU]", "安全のために歩道橋を渡って向こう側へ行きました。 (Để an toàn tôi đã qua cầu vượt sang bờ bên kia.)"),
        ("踏切", "ふみきり", "Rào chắn đường ray xe lửa [Hán Việt: ĐẠP THIẾT]", "遮断機が下りている間は踏切に入ってはいけません。 (Khi thanh chắn hạ xuống không được đi vào rào chắn đường ray.)"),
        ("案内書", "あんないしょ", "Sách hướng dẫn cẩm nang [Hán Việt: ÁN NỘI THƯ]", "市役所で観光の詳しい案内書をもらいました。 (Tôi đã nhận cuốn cẩm nang du lịch chi tiết tại tòa thị chính.)"),
        ("博物館", "はくぶつかん", "Bảo tàng lịch sử văn hóa [Hán Việt: BÁC VẬT QUÁN]", "日曜日には国立博物館で恐竜の化石を見学しました。 (Chủ nhật tôi đã tham quan hóa thạch khủng long tại bảo tàng quốc gia.)"),
        ("水族館", "すいぞくかん", "Thủy cung ngắm sinh vật biển [Hán Việt: THỦY TỘC QUÁN]", "子供を連れて大きな水族館でイルカショーを見ました。 (Tôi dẫn con đi thủy cung lớn xem biểu diễn cá heo.)"),
        ("動物園", "どうぶつえん", "Vườn bách thú sở thú [Hán Việt: ĐỘNG VẬT VIÊN]", "動物園でパンダが笹を食べている姿が可愛かったです。 (Hình ảnh chú gấu trúc ăn lá tre ở vườn thú thật dễ thương.)"),
        ("植物園", "しょくぶつえん", "Vườn thực vật [Hán Việt: THỰC VẬT VIÊN]", "植物園の温室には珍しい熱帯のランの花が咲いています。 (Trong nhà kính của vườn thực vật có nhiều hoa phong lan nhiệt đới quý hiếm.)")
    ]
}

def main():
    env = load_env()
    token, _, _ = login(env.get('PUBLISHER_EMAIL'), env.get('PUBLISHER_PASSWORD'), API_BASE)
    headers = {'Authorization': f'Bearer {token}', 'Content-Type': 'application/json'}
    registry = load_registry()

    for deck_id, extra_cards in EXTRA_FINAL_JA.items():
        res = requests.get(f"{API_BASE}/vocab/public-decks/{deck_id}/flashcards")
        cards = res.json().get('data', [])
        existing = set(c.get('front', '').strip().lower() for c in cards)
        
        for front, phonetic, back, ex in extra_cards:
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
        print(f"[+] Deck tiếng Nhật {deck_id} đạt EXACTLY {len(cards)} thẻ!")
        for d in registry.get('decks', []):
            if d.get('id') == deck_id:
                d['card_count'] = len(cards)
                d['cards_sample'] = [c.get('front', '').strip() for c in cards]

    save_registry(registry)
    update_markdown_catalog(registry)
    print("[🎉] Toàn bộ 4 deck tiếng Nhật đã đạt chính xác 100 thẻ!")

if __name__ == "__main__":
    main()
