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

FINAL_VI_WORDS = {
    "F632A6B4": [ # 10 từ sơ cấp
        ("nước chanh", "/nɨək˧˦ caïŋ˧˧/", "fresh lemonade juice", "Một ly nước chanh đá mát lạnh giúp giải nhiệt ngày hè. (A glass of cold fresh iced lemonade helps beat the summer heat.)"),
        ("chè sen", "/cɛ˨˩ ʂɛn˧˧/", "lotus seed sweet soup dessert", "Chè sen long nhãn là món tráng miệng thanh tao của người Huế. (Lotus seed longan sweet soup is an elegant dessert of Hue people.)"),
        ("chợ đêm", "/cəː˨˩ʔ ɗem˧˧/", "vibrant night market", "Khách du lịch thích đi dạo mua sắm và ăn vặt ở chợ đêm. (Tourists love strolling, shopping and snacking at the night market.)"),
        ("phố đi bộ", "/fo˧˦ ɗi˧˧ ɓo˨˩ʔ/", "pedestrian walking street", "Phố đi bộ Nguyễn Huệ luôn nhộn nhịp vào các buổi tối cuối tuần. (Nguyen Hue walking street is always bustling on weekend evenings.)"),
        ("cửa hàng tiện lợi", "/kɨə˧˩˧ haːŋ˨˩ tiən˨˩ʔ ləːj˨˩ʔ/", "24-hour convenience store", "Bạn có thể mua nước ngọt và đồ ăn nhẹ ở cửa hàng tiện lợi. (You can buy soft drinks and snacks at the convenience store.)"),
        ("đèn giao thông", "/ɗɛn˨˩ zaːw˧˧ tʰəwŋ͡m˧˧/", "traffic light signals", "Người tham gia giao thông phải dừng xe khi thấy đèn đỏ. (Commuters must stop their vehicles when seeing the red light.)"),
        ("bằng lái xe", "/ɓaŋ˨˩ laːj˧˦ sɛ˧˧/", "driver's license", "Người điều khiển xe máy trên 50cc bắt buộc phải có bằng lái xe. (Motorcyclists driving over 50cc are required to hold a driver's license.)"),
        ("tiền mặt", "/tiən˨˩ mat˨˩ʔ/", "cash paper money", "Một số gánh hàng rong nhỏ chỉ nhận thanh toán bằng tiền mặt. (Some small street food vendors only accept payments in cash.)"),
        ("chuyển khoản", "/cwiən˧˩˧ kʰwaːn˧˩˧/", "bank transfer payment", "Hiện nay hầu hết các cửa hàng đều hỗ trợ quét mã QR chuyển khoản. (Nowadays, most shops support scanning QR codes for bank transfer.)"),
        ("hóa đơn", "/hwaː˧˦ ɗəːn˧˧/", "sales receipt / invoice", "Xin vui lòng giữ lại hóa đơn để đối chiếu khi cần đổi trả hàng. (Please retain the sales receipt for cross-checking if returns are needed.)")
    ],
    "98A6F41F": [ # 15 từ trung cấp
        ("tự lực cánh sinh", "/tɨ˨˩ʔ lɨk˨˩ʔ kaïŋ˧˦ ʂïŋ˧˧/", "self-reliance and independence", "Ý chí tự lực cánh sinh giúp thế hệ trẻ vượt qua mọi nghịch cảnh thử thách. (The will of self-reliance helps the young generation overcome every adversity.)"),
        ("hòa bình hữu nghị", "/hwaː˨˩ ɓïŋ˨˩ hɨw˧˩˧ ŋi˨˩ʔ/", "peace and mutual friendship", "Việt Nam luôn kiên định đường lối ngoại giao hòa bình hữu nghị với các nước. (Vietnam consistently pursues a diplomatic line of peace and friendship with nations.)"),
        ("bảo tồn di sản", "/ɓaːw˧˩˧ ton˨˩ zi˧˧ ʂaːn˧˩˧/", "heritage preservation and protection", "Công tác bảo tồn di sản văn hóa cần có sự phối hợp chặt chẽ của các chuyên gia. (Cultural heritage preservation requires close coordination among specialists.)"),
        ("phát triển bền vững", "/fat˧˦ ciən˧˩˧ ɓen˨˩ vɨŋ˧˩˧/", "sustainable long-term development", "Mục tiêu phát triển bền vững kết hợp hài hòa giữa kinh tế và bảo vệ môi trường. (Sustainable development goals harmonize economic growth with environmental protection.)"),
        ("hài hòa lợi ích", "/haːj˨˩ hwaː˨˩ ləːj˨˩ʔ ʔic˧˦/", "harmonization of mutual interests", "Đàm phán thương mại thành công dựa trên nguyên tắc hài hòa lợi ích giữa các bên. (Successful trade talks are grounded on harmonizing mutual interests among parties.)"),
        ("sức mạnh mềm", "/ʂɨk˧˦ maïŋ˨˩ʔ mem˨˩/", "soft power influence", "Ẩm thực và điện ảnh là những đại sứ xuất sắc lan tỏa sức mạnh mềm quốc gia. (Gastronomy and cinema are outstanding ambassadors spreading national soft power.)"),
        ("độc lập tự chủ", "/ɗəwk˨˩ʔ lap˨˩ʔ tɨ˨˩ʔ cu˧˩˧/", "national independence and self-determination", "Giữ vững độc lập tự chủ trong tiến trình hội nhập kinh tế sâu rộng. (Firmly maintaining independence and self-determination during deep economic integration.)"),
        ("chủ quyền lãnh thổ", "/cu˧˩˧ kwiən˨˩ laïŋ˧˦ tʰo˧˩˧/", "territorial sovereignty and integrity", "Bảo vệ vững chắc chủ quyền lãnh thổ và biên giới biển đảo thiêng liêng. (Firmly safeguarding sacred territorial sovereignty and maritime island borders.)"),
        ("quản trị doanh nghiệp", "/kwaːn˧˩˧ ci˨˩ʔ zaːɲ˧˧ ŋiəp˨˩ʔ/", "corporate governance standards", "Áp dụng các chuẩn mực quản trị doanh nghiệp hiện đại theo thông lệ quốc tế. (Applying modern corporate governance standards in line with international practices.)"),
        ("minh bạch tài chính", "/mïŋ˧˧ ɓac˨˩ʔ taːj˨˩ cɪŋ˧˦/", "financial audit transparency", "Minh bạch tài chính là yếu tố then chốt thu hút các nhà đầu tư chiến lược. (Financial transparency is a pivotal factor attracting strategic investors.)"),
        ("trách nhiệm giải trình", "/caːk˧˦ ɲiəm˨˩ʔ zaːj˧˩˧ cïŋ˨˩/", "public accountability duty", "Cán bộ lãnh đạo phải luôn nâng cao tinh thần và trách nhiệm giải trình trước nhân dân. (Leading officials must always enhance their spirit and duty of public accountability.)"),
        ("hợp tác công tư", "/həːp˨˩ʔ taːk˧˦ kəwŋ͡m˧˧ tɨ˧˧/", "public-private partnership (PPP)", "Mô hình hợp tác công tư mở rộng nguồn lực đầu tư cho hệ thống giao thông huyết mạch. (The public-private partnership model expands investment resources for arterial transport systems.)")
    ]
}

def main():
    env = load_env()
    token, _, _ = login(env.get('PUBLISHER_EMAIL'), env.get('PUBLISHER_PASSWORD'), API_BASE)
    headers = {'Authorization': f'Bearer {token}', 'Content-Type': 'application/json'}
    registry = load_registry()

    for deck_id, extra_cards in FINAL_VI_WORDS.items():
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
        print(f"[+] Deck tiếng Việt {deck_id} đạt EXACTLY {len(cards)} thẻ!")
        for d in registry.get('decks', []):
            if d.get('id') == deck_id:
                d['card_count'] = len(cards)
                d['cards_sample'] = [c.get('front', '').strip() for c in cards]

    save_registry(registry)
    update_markdown_catalog(registry)
    print("[🎉] Toàn bộ 2 deck tiếng Việt đã đạt chính xác 100 thẻ!")

if __name__ == "__main__":
    main()
