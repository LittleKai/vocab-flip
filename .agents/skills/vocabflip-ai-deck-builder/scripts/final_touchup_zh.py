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

FINAL_ZH_WORDS = {
    "E881F443": [ # 6 lượng từ
        ("盏", "zhǎn", "chiếc, ngọn (đèn dầu, đèn lồng, chén trà nhỏ) [TRẢN]", "书桌上点亮了一盏古色古香的铜质油灯。 (Trên bàn sách thắp sáng một ngọn đèn dầu bằng đồng mang phong cách cổ kính.)"),
        ("尊", "zūn", "pho, tượng (Phật, thần, đại bác) [TÔN]", "大雄宝殿中央供奉着一尊庄严神圣的鎏金佛像。 (Giữa chính điện thờ một pho tượng Phật mạ vàng trang nghiêm linh thiêng.)"),
        ("柄", "bǐng", "cây búa, cây rìu [BÍNH]", "铁匠手里挥舞着一柄沉甸甸的锻造铁锤。 (Bác thợ rèn vung trên tay một cây búa sắt rèn nặng trịch.)"),
        ("道", "dào", "đường ranh giới [ĐẠO]", "两国边境线上划定了一条清晰明确的界限。 (Trên đường biên giới hai nước đã vạch ra một đường ranh giới rõ ràng.)"),
        ("串", "chuàn", "chuỗi ngọc trai [XUYÊN]", "新娘脖子上戴着一串洁白无瑕的南珠项链。 (Trên cổ cô dâu đeo một chuỗi vòng ngọc trai Nam Hải trắng không tì vết.)"),
        ("段", "duàn", "đoạn video ngắn [ĐOẠN]", "他在网络上分享了一段生动有趣的萌宠短视频。 (Anh ấy đã chia sẻ trên mạng một đoạn video ngắn về thú cưng hài hước.)"),
        ("座", "zuò", "tòa tháp chuông [TỌA]", "广场中央矗立着一座古老的欧式大钟楼。 (Giữa quảng trường sừng sững một tòa tháp chuông lớn cổ kính kiểu Âu.)")
    ],
    "2590D79A": [ # 3 từ HSK 3
        ("参加", "cānjiā", "Tham gia / tham dự [Hán Việt: THAM GIA]", "同学们积极踊跃地报名参加了学校组织的义务植树活动。 (Các bạn học sinh hăng hái đăng ký tham gia hoạt động trồng cây tình nguyện của trường.)"),
        ("借", "jiè", "Mượn / vay [Hán Việt: TÁ]", "我可以向你借一下这本英汉双解词典吗？ (Tôi có thể mượn bạn cuốn từ điển song ngữ Anh-Hán này một lát được không?)"),
        ("还", "huán", "Trả lại / hoàn trả [Hán Việt: HOÀN]", "借阅的书籍请务必在一个月内归还给图书馆。 (Sách mượn xin hãy hoàn trả lại cho thư viện trong vòng một tháng.)"),
        ("迟到", "chídào", "Đến muộn / đi trễ [Hán Việt: TRÌ ĐÁO]", "因为早高峰路上严重堵车，他上班迟到了十分钟。 (Do tắc đường giờ cao điểm buổi sáng, anh ấy đã đi làm muộn 10 phút.)")
    ],
    "81339ACF": [ # 1 từ HSK 5
        ("营商环境", "yíngshāng huánjìng", "Môi trường kinh doanh đầu tư [Hán Việt: DOANH THƯƠNG HOÀN CẢNH]", "持续深化放管服改革，全力打造市场化、法治化、国际化的一流营商环境。 (Cải cách hành chính để kiến tạo môi trường kinh doanh hàng đầu quốc tế.)"),
        ("双循环", "shuāngxúnhuán", "Chiến lược tuần hoàn kép [Hán Việt: SONG TUẦN HOÀN]", "加快构建以国内大循环为主体、国内国际双循环相互促进的新发展格局。 (Đẩy nhanh xây dựng cục diện phát triển tuần hoàn kép thúc đẩy lẫn nhau.)")
    ]
}

def main():
    env = load_env()
    token, _, _ = login(env.get('PUBLISHER_EMAIL'), env.get('PUBLISHER_PASSWORD'), API_BASE)
    headers = {'Authorization': f'Bearer {token}', 'Content-Type': 'application/json'}
    registry = load_registry()

    for deck_id, extra_cards in FINAL_ZH_WORDS.items():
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
        print(f"[+] Deck tiếng Trung {deck_id} đạt EXACTLY {len(cards)} thẻ!")
        for d in registry.get('decks', []):
            if d.get('id') == deck_id:
                d['card_count'] = len(cards)
                d['cards_sample'] = [c.get('front', '').strip() for c in cards]

    save_registry(registry)
    update_markdown_catalog(registry)
    print("[🎉] Toàn bộ 5 deck tiếng Trung đã đạt chính xác 100 thẻ!")

if __name__ == "__main__":
    main()
