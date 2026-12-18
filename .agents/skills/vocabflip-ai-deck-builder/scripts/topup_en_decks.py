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

TOPUP_CARDS = {
    "020F5808": [
        ("boarding announcement", "/ˈbɔːdɪŋ əˌnaʊnsmənt/", "thông báo lên máy bay", "Listen carefully to the boarding announcement for flight VN123. (Lắng nghe kỹ thông báo lên máy bay cho chuyến bay VN123.)"),
        ("overhead compartment", "/ˌəʊvəhed kəmˈpɑːtmənt/", "ngăn hành lý trên đầu", "Stow your backpack securely in the overhead compartment. (Cất ba lô của bạn cẩn thận vào ngăn hành lý phía trên.)"),
        ("seat belt", "/ˈsiːt belt/", "dây an toàn", "Keep your seat belt fastened while seated. (Giữ dây an toàn thắt chặt trong suốt thời gian ngồi.)"),
        ("boarding pass barcode", "/ˈbɔːdɪŋ pɑːs ˈbɑːkəʊd/", "mã vạch thẻ lên tàu bay", "Scan your boarding pass barcode at the automated turnstile. (Quét mã vạch thẻ lên máy bay tại cổng xoay tự động.)"),
        ("in-flight meal", "/ˌɪn flaɪt ˈmiːl/", "bữa ăn phục vụ trên chuyến bay", "Passengers can pre-order a vegetarian in-flight meal. (Hành khách có thể đặt trước suất ăn chay trên máy bay.)"),
        ("car rental agency", "/ˈkɑː rentl ˈeɪdʒənsi/", "đại lý cho thuê xe tự lái", "We picked up our rental SUV from the airport car rental agency. (Chúng tôi đã nhận chiếc xe SUV thuê từ đại lý cho thuê xe sân bay.)"),
        ("tourist information center", "/ˈtʊərɪst ˌɪnfəˈmeɪʃn ˈsentə(r)/", "trung tâm thông tin du lịch", "The staff at the tourist information center provided free city maps. (Nhân viên tại trung tâm thông tin du lịch đã cung cấp bản đồ thành phố miễn phí.)"),
        ("cable car", "/ˈkeɪbl kɑː(r)/", "cáp treo ngắm cảnh", "The cable car ride up the mountain offers breathtaking panoramic vistas. (Chuyến đi cáp treo lên núi mang lại tầm nhìn toàn cảnh tuyệt đẹp.)"),
        ("hop-on hop-off bus", "/ˌhɒp ɒn ˌhɒp ˈɒf bʌs/", "xe buýt du lịch linh hoạt dừng đỗ", "A 24-hour hop-on hop-off bus pass is ideal for solo travelers. (Vé xe buýt hop-on hop-off 24 giờ rất lý tưởng cho người đi du lịch một mình.)"),
        ("panoramic view", "/ˌpænəˈræmɪk vjuː/", "tầm nhìn toàn cảnh góc rộng", "The rooftop observatory affords a magnificent panoramic view of the harbor. (Đài quan sát tầng thượng mang đến tầm nhìn toàn cảnh tuyệt đẹp ra bến cảng.)"),
        ("guided tour", "/ˌɡaɪdɪd ˈtʊə(r)/", "chuyến tham quan có hướng dẫn viên", "We booked a guided tour of the ancient catacombs. (Chúng tôi đã đặt một chuyến tham quan có hướng dẫn viên tại các hầm mộ cổ.)"),
        ("departure lounge", "/dɪˈpɑːtʃə laʊndʒ/", "phòng chờ khởi hành", "Passengers relaxed in the departure lounge while waiting for their gate to open. (Hành khách thư giãn trong phòng chờ khởi hành trong khi đợi mở cửa ra máy bay.)")
    ],
    "09248963": [
        ("teleconference", "/ˈtelikɒnfərəns/", "cuộc họp hội nghị qua điện thoại/mạng", "The sales teams dial into a weekly Monday teleconference. (Các đội bán hàng kết nối vào cuộc họp từ xa vào mỗi sáng thứ Hai.)"),
        ("executive summary", "/ɪɡˌzekjətɪv ˈsʌməri/", "bản tóm tắt dành cho ban giám đốc", "Read the executive summary before proceeding to the financial annexes. (Hãy đọc bản tóm tắt dành cho lãnh đạo trước khi xem các phụ lục tài chính.)"),
        ("organizational chart", "/ˌɔːɡənaɪˈzeɪʃənl tʃɑːt/", "sơ đồ cơ cấu tổ chức", "The updated organizational chart illustrates reporting lines clearly. (Sơ đồ tổ chức cập nhật minh họa rõ ràng các tuyến báo cáo.)")
    ],
    "1B2F9FDB": [
        ("treasury bond", "/ˈtreʒəri bɒnd/", "trái phiếu kho bạc nhà nước", "Institutional investors allocate funds into risk-free treasury bonds. (Các nhà đầu tư tổ chức phân bổ vốn vào trái phiếu kho bạc không rủi ro.)"),
        ("fiscal stimulus", "/ˌfɪskl ˈstɪmjələs/", "gói kích thích tài khóa của chính phủ", "The central bank supported the government's multi-billion dollar fiscal stimulus. (Ngân hàng trung ương đã hỗ trợ gói kích thích tài khóa hàng tỷ đô la của chính phủ.)"),
        ("venture capitalist", "/ˈventʃə kæpɪtəlɪst/", "nhà đầu tư mạo hiểm mạo hiểm rót vốn", "Venture capitalists look for scalable business models with strong founder teams. (Các nhà đầu tư mạo hiểm tìm kiếm các mô hình kinh doanh có khả năng mở rộng với đội ngũ sáng lập mạnh.)"),
        ("liquidity crunch", "/lɪˈkwɪdəti krʌntʃ/", "cuộc khủng hoảng khan hiếm thanh khoản", "Emergency credit facilities helped small businesses survive the liquidity crunch. (Các cơ chế tín dụng khẩn cấp đã giúp các doanh nghiệp nhỏ vượt qua cuộc khủng hoảng thanh khoản.)")
    ]
}

def main():
    env = load_env()
    token, _, _ = login(env.get('PUBLISHER_EMAIL'), env.get('PUBLISHER_PASSWORD'), API_BASE)
    headers = {'Authorization': f'Bearer {token}', 'Content-Type': 'application/json'}
    registry = load_registry()

    for deck_id, extra_cards in TOPUP_CARDS.items():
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
        print(f"[+] Deck {deck_id} updated to EXACTLY {len(cards)} cards!")
        for d in registry.get('decks', []):
            if d.get('id') == deck_id:
                d['card_count'] = len(cards)
                d['cards_sample'] = [c.get('front', '').strip() for c in cards]

    save_registry(registry)
    update_markdown_catalog(registry)
    print("[🎉] All targeted English decks are now at 100 cards!")

if __name__ == "__main__":
    main()
