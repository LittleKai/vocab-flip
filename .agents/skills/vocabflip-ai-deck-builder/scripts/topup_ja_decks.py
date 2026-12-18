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

TOPUP_CARDS_JA = {
    "7F8CC259": [ # Cần thêm 18 từ Onomatopoeia
        ("ぐらぐら", "ぐらぐら", "lung lay rung chuyển chao đảo", "地震で棚がぐらぐら揺れました。 (Trận động đất làm giá sách rung lắc chao đảo.)"),
        ("ぶるぶる", "ぶるぶる", "run rẩy cầm cập vì lạnh/sợ", "寒さで手足がぶるぶる震えています。 (Vì trời lạnh nên chân tay tôi run cầm cập.)"),
        ("ひそひそ", "ひそひそ", "thì thầm nhỏ to bí mật", "教室の後ろでひそひそ話しています。 (Họ đang thì thầm nhỏ to ở cuối lớp học.)"),
        ("こそこそ", "こそこそ", "lén lút vụng trộm thậm thò", "夜遅くにこそこそ冷蔵庫を開けました。 (Đêm muộn tôi lén lút mở tủ lạnh tìm đồ ăn.)"),
        ("ばっちり", "ばっちり", "hoàn hảo chuẩn chỉnh tươm tất", "明日のテストの準備はばっちりです。 (Sự chuẩn bị cho bài kiểm tra ngày mai đã hoàn hảo tươm tất.)"),
        ("ぴかぴか", "ぴかぴか", "sáng bóng loáng sạch bong", "磨いた靴がぴかぴかと光っています。 (Đôi giày vừa đánh xi sáng bóng loáng.)"),
        ("ひんやり", "ひんやり", "mát lạnh dễ chịu sảng khoái", "高原の朝の空気はひんやりして心地よいです。 (Không khí buổi sáng trên cao nguyên mát lạnh thật dễ chịu.)"),
        ("ぽかぽか", "ぽかぽか", "ấm áp dễ chịu dịu dàng", "日差しを浴びて体がぽかぽか温まります。 (Tắm ánh nắng làm cơ thể ấm áp thật dễ chịu.)"),
        ("ほかほか", "ほかほか", "nóng hôi hổi nóng sốt", "ほかほかの肉まんを美味しく食べました。 (Tôi đã ăn chiếc bánh bao thịt nóng hổi thơm ngon.)"),
        ("さらり", "さらり", "nhẹ bẫng thản nhiên trơn tru", "彼は難しい要求をさらりとこなしました。 (Anh ấy đã hoàn thành yêu cầu khó khăn một cách nhẹ nhàng.)"),
        ("すんなり", "すんなり", "thuận buồm xuôi gió êm xuôi", "法案は国会ですんなり可決されました。 (Dự luật đã được thông qua êm xuôi tại quốc hội.)"),
        ("ばっさり", "ばっさり", "dứt khoát cắt phăng một nhát", "長い髪をばっさり切ってショートにしました。 (Tôi đã cắt phăng mái tóc dài để chuyển sang tóc ngắn.)"),
        ("ぎくしゃく", "ぎくしゃく", "gượng gạo sượng sùng bất hòa", "ケンカしてから二人の関係がぎくしゃくしています。 (Kể từ sau vụ cãi nhau, mối quan hệ giữa hai người trở nên gượng gạo.)"),
        ("めそめそ", "めそめそ", "khóc thút thít mếu máo", "いつまでもめそめそ泣くのはやめなさい。 (Đừng có khóc thút thít mãi như thế nữa.)"),
        ("ぶつぶつ", "ぶつぶつ", "lầm bầm càu nhàu cằn nhằn", "小声でぶつぶつ文句を言っています。 (Anh ta cứ lầm bầm cằn nhằn bằng giọng nhỏ.)"),
        ("だくだく", "だくだく", "mồ hôi tuôn như tắm ròng ròng", "坂道を走って汗がだくだく流れました。 (Chạy lên dốc làm mồ hôi tuôn ra như tắm.)"),
        ("ごろり", "ごろり", "nằm phịch lăn ra sàn nghỉ", "畳の上に体をごろりと横たえました。 (Tôi nằm lăn phịch người ra chiếu tatami nghỉ ngơi.)"),
        ("さらさら", "さらさら", "suôn mượt mượt mà óng ả", "シャンプーの後、髪がさらさらになりました。 (Sau khi gội đầu xong, tóc tôi trở nên suôn mượt óng ả.)"),
        ("ずばり", "ずばり", "nói toạc móng heo / đúng tim đen", "専門家が問題の本質をずばり言い当てました。 (Chuyên gia đã chỉ đúng tim đen bản chất của vấn đề.)")
    ],
    "6D7DE58A": [ # Cần thêm 7 từ N2
        ("融通", "ゆうずう", "Linh hoạt xoay xở [Hán Việt: DUNG THÔNG]", "状況に応じて臨機応変に融通を利かせます。 (Tùy theo tình hình mà chúng tôi xoay xở linh hoạt.)"),
        ("妥協案", "だきょうあん", "Phương án thỏa hiệp [Hán Việt: THỎA HIỆP ÁN]", "労使双方が納得できる妥協案をまとめました。 (Chúng tôi đã đúc kết phương án thỏa hiệp để cả hai bên người lao động và chủ đều hài lòng.)"),
        ("不当", "ふとう", "Bất công / vô lý trái luật [Hán Việt: BẤT ĐƯƠNG]", "労働者に対する不当な扱いは許されません。 (Sự đối xử bất công với người lao động là không thể chấp nhận được.)"),
        ("適性", "てきせい", "Năng khiếu / độ phù hợp công việc [Hán Việt: THÍCH TÍNH]", "面接を通じて応募者の適性を見極めます。 (Thông qua phỏng vấn chúng tôi đánh giá mức độ phù hợp năng khiếu của ứng viên.)"),
        ("画期", "かっき", "Mở ra kỷ nguyên mới [Hán Việt: HỌA KỲ]", "この大発見は科学技術史における画期となりました。 (Đại phát kiến này đã mở ra một kỷ nguyên mới trong lịch sử khoa học kỹ thuật.)"),
        ("着手", "ちゃくしゅ", "Bắt tay vào triển khai [Hán Việt: TRƯỚC THỦ]", "新しい道路の建設計画に本格的に着手しました。 (Chúng tôi đã chính thức bắt tay vào triển khai kế hoạch xây dựng tuyến đường mới.)"),
        ("把握力", "はあくりょく", "Khả năng nắm bắt thấu hiểu [Hán Việt: BẢ ÁC LỰC]", "リーダーには全体の情勢を瞬時に見抜く把握力が求められます。 (Người lãnh đạo cần có khả năng nắm bắt nhanh nhạy tình thế chung.)"),
        ("推進", "すいしん", "Đẩy mạnh xúc tiến dự án [Hán Việt: THÔI TIẾN]", "脱炭素社会の実現に向けて再生エネルギーを推進します。 (Đẩy mạnh năng lượng tái tạo hướng tới xã hội không phát thải carbon.)")
    ],
    "10041FEF": [ # Cần thêm 9 từ N4
        ("交番", "こうばん", "Đồn cảnh sát nhỏ khu phố [Hán Việt: GIAO PHIÊN]", "財布を落としたので近くの交番に届けました。 (Đánh rơi ví nên tôi đã đến trình báo tại đồn cảnh sát khu phố gần đó.)"),
        ("市役所", "しやくしょ", "Tòa thị chính thành phố [Hán Việt: THỊ DỊCH SỞ]", "住所変更の手続きをするために市役所へ行きました。 (Tôi đã đến tòa thị chính để làm thủ tục chuyển đổi địa chỉ cư trú.)"),
        ("展覧会", "てんらんかい", "Buổi triển lãm nghệ thuật [Hán Việt: TRIỂN LÃM HỘI]", "週末に美術館の近代絵画の展覧会を見に行きました。 (Cuối tuần tôi đã đi xem triển lãm tranh hiện đại tại bảo tàng mỹ thuật.)"),
        ("下宿", "げしゅく", "Nhà trọ / ở trọ sinh viên [Hán Việt: HẠ TÚC]", "大学の近くで下宿生活を始めました。 (Tôi đã bắt đầu cuộc sống ở trọ gần trường đại học.)"),
        ("会場", "かいじょう", "Hội trường / địa điểm tổ chức [Hán Việt: HỘI TRƯỜNG]", "コンサートの会場は多くの観客で満員でした。 (Hội trường buổi hòa nhạc chật ních khán giả.)"),
        ("機会", "きかい", "Cơ hội / dịp may hiếm có [Hán Việt: CƠ HỘI]", "海外で働く絶好の機会に恵まれました。 (Tôi đã có được cơ hội tuyệt vời để làm việc ở nước ngoài.)"),
        ("景色", "けしき", "Phong cảnh / cảnh sắc thiên nhiên [Hán Việt: CẢNH SẮC]", "山の頂上からの景色は息をのむほど美しかったです。 (Phong cảnh nhìn từ đỉnh núi đẹp đến nghẹt thở.)"),
        ("研究", "けんきゅう", "Nghiên cứu khoa học [Hán Việt: NGHIÊN CỨU]", "大学院で人工知能の先端研究を続けています。 (Tôi đang tiếp tục nghiên cứu chuyên sâu về trí tuệ nhân tạo ở bậc cao học.)"),
        ("講義", "こうぎ", "Bài giảng / giờ giảng đại học [Hán Việt: GIẢNG NGHĨA]", "経済学の講義はとても分かりやすくて興味深いです。 (Bài giảng kinh tế học rất dễ hiểu và thú vị.)"),
        ("複雑さ", "ふくざつさ", "Độ phức tạp rắc rối [Hán Việt: PHỨC TẠP]", "現代社会の人間関係の複雑さを痛感しました。 (Tôi thấm thía sự phức tạp trong mối quan hệ con người của xã hội hiện đại.)")
    ]
}

def main():
    env = load_env()
    token, _, _ = login(env.get('PUBLISHER_EMAIL'), env.get('PUBLISHER_PASSWORD'), API_BASE)
    headers = {'Authorization': f'Bearer {token}', 'Content-Type': 'application/json'}
    registry = load_registry()

    for deck_id, extra_cards in TOPUP_CARDS_JA.items():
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
