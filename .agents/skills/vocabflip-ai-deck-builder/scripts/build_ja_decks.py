#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
build_ja_decks.py - Sinh 2 bộ thẻ tiếng Nhật luyện thi JLPT N2 và JLPT N4
"""

import os
import json
import shutil
from manage_registry import check_words, load_registry

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
SKILL_ROOT = os.path.abspath(os.path.join(SCRIPT_DIR, ".."))
TMP_DIR = os.path.join(SKILL_ROOT, "tmp")
COVERS_DIR = os.path.join(TMP_DIR, "covers")
os.makedirs(COVERS_DIR, exist_ok=True)

# Đường dẫn ảnh bìa đã sinh bởi AI
COVER_N2_SRC = r"C:\Users\XEON\.gemini\antigravity-cli\brain\d5e24303-0354-4d5e-a07f-51546191f34d\jlpt_n2_cover_1789821085604.jpg"
COVER_N4_SRC = r"C:\Users\XEON\.gemini\antigravity-cli\brain\d5e24303-0354-4d5e-a07f-51546191f34d\jlpt_n4_cover_1789821106545.jpg"

COVER_N2_DST = os.path.join(COVERS_DIR, "jlpt_n2_core.jpg")
COVER_N4_DST = os.path.join(COVERS_DIR, "jlpt_n4_essential.jpg")

if os.path.exists(COVER_N2_SRC):
    shutil.copy2(COVER_N2_SRC, COVER_N2_DST)
if os.path.exists(COVER_N4_SRC):
    shutil.copy2(COVER_N4_SRC, COVER_N4_DST)

# -------------------------------------------------------------
# 1. DECK 1: JLPT N2 - Động Từ & Danh Từ Nâng Cao
# -------------------------------------------------------------
jlpt_n2_cards_raw = [
    ("把握", "はあく", "Nắm bắt / thấu hiểu rõ tình hình [Hán Việt: BẢ ÁC]", "現状を正確に把握することが重要です。 (Việc nắm bắt chính xác hiện trạng là vô cùng quan trọng.)"),
    ("妥協", "だきょう", "Thỏa hiệp / nhân nhượng [Hán Việt: THỎA HIỆP]", "双方が歩み寄り、妥協案を見つけました。 (Hai bên cùng nhượng bộ và đã tìm thấy phương án thỏa hiệp.)"),
    ("維持", "いじ", "Duy trì / giữ vững trạng thái [Hán Việt: DUY TRÌ]", "健康を維持するために毎日運動しています。 (Tôi tập thể dục mỗi ngày để duy trì sức khỏe.)"),
    ("考慮", "こうりょ", "Xem xét / cân nhắc cẩn thận [Hán Việt: KHẢO LỰ]", "周囲の意見も十分に考慮してください。 (Xin hãy cân nhắc kỹ lưỡng cả ý kiến của những người xung quanh.)"),
    ("措置", "そち", "Biện pháp / xử trí tình huống [Hán Việt: THỐ TRÍ]", "政府は緊急の経済措置を発表しました。 (Chính phủ đã công bố các biện pháp kinh tế khẩn cấp.)"),
    ("促進", "そくしん", "Thúc đẩy / xúc tiến tiến độ [Hán Việt: XÚC TIẾN]", "新技術の導入が作業の効率化を促進します。 (Việc áp dụng công nghệ mới sẽ thúc đẩy nâng cao hiệu quả công việc.)"),
    ("克服", "こくふく", "Khắc phục / vượt qua khó khăn [Hán Việt: KHẮC PHỤC]", "チーム全員で幾多の困難を克服しました。 (Cả đội đã cùng nhau vượt qua vô vàn khó khăn.)"),
    ("配慮", "はいりょ", "Quan tâm / chăm sóc / để tâm chu đáo [Hán Việt: PHỐI LỰ]", "環境への配慮が求められる時代です。 (Đây là thời đại mà sự quan tâm đến môi trường luôn được đề cao.)"),
    ("指摘", "してき", "Chỉ trích / chỉ ra điểm sai sót [Hán Việt: CHỈ TRÍCH]", "先輩にレポートの誤りを指摘されました。 (Tôi đã được tiền bối chỉ ra những lỗi sai trong bài báo cáo.)"),
    ("模索", "もさく", "Tìm tòi / mò mẫm tìm giải pháp [Hán Việt: MÔ TÁC]", "新しいビジネスモデルを模索しています。 (Chúng tôi đang tìm tòi mô hình kinh doanh mới.)"),
    ("反映", "はんえい", "Phản ánh / phản chiếu [Hán Việt: PHẢN ÁNH]", "国民の意見が新しい政策に反映されました。 (Ý kiến của người dân đã được phản ánh vào chính sách mới.)"),
    ("普及", "ふきゅう", "Phổ cập / nhân rộng phổ biến [Hán Việt: PHỔ CẬP]", "スマートフォンの普及により生活が一変しました。 (Cuộc sống đã hoàn toàn thay đổi nhờ sự phổ cập của điện thoại thông minh.)"),
    ("蓄積", "ちくせき", "Tích lũy / tích tụ kinh nghiệm [Hán Việt: SÚC TÍCH]", "長年の経験の蓄積が成果につながりました。 (Sự tích lũy kinh nghiệm nhiều năm đã dẫn đến thành quả này.)"),
    ("該当", "がいとう", "Tương ứng / thuộc diện áp dụng [Hán Việt: CAI ĐƯƠNG]", "条件に該当する方のみご応募いただけます。 (Chỉ những người thuộc diện đáp ứng đủ điều kiện mới có thể ứng tuyển.)"),
    ("適応", "てきおう", "Thích ứng / thích nghi môi trường mới [Hán Việt: THÍCH ỨNG]", "新しい職場環境に早く適応したいです。 (Tôi muốn nhanh chóng thích ứng với môi trường làm việc mới.)"),
    ("介入", "かいにゅう", "Can thiệp vào công việc nội bộ [Hán Việt: GIỚI NHẬP]", "他国の内政に介入することは許されません。 (Việc can thiệp vào công việc nội bộ nước khác là không được phép.)"),
    ("一環", "いっかん", "Một phần / một mắt xích trong chuỗi [Hán Việt: NHẤT HOÀN]", "地域貢献活動の一環として清掃を行いました。 (Chúng tôi đã tổ chức dọn dẹp như một phần của hoạt động cống hiến cho cộng đồng.)"),
    ("見解", "けんかい", "Quan điểm / cách nhìn nhận vấn đề [Hán Việt: KIẾN GIẢI]", "専門家の間でも見解が分かれています。 (Ngay giữa các chuyên gia thì quan điểm cũng đang có sự chia rẽ.)"),
    ("意向", "いこう", "Ý định / nguyện vọng cá nhân [Hán Việt: Ý HƯỚNG]", "本人の意向を尊重して決定します。 (Chúng tôi sẽ quyết định trên tinh thần tôn trọng nguyện vọng của đương sự.)"),
    ("懸念", "けねん", "Mối lo ngại / e ngại rủi ro [Hán Việt: HUYỀN NIỆM]", "景気の先行きに対する懸念が高まっています。 (Mối lo ngại đối với triển vọng nền kinh tế đang ngày càng gia tăng.)"),
    ("偏見", "へんけん", "Định kiến / thành kiến phiến diện [Hán Việt: THIÊN KIẾN]", "偏見を持たずに相手の話を聞くことが大切です。 (Điều quan trọng là lắng nghe câu chuyện của người khác mà không có định kiến.)"),
    ("根拠", "こんきょ", "Căn cứ / cơ sở xác thực [Hán Việt: CĂN CỨ]", "その主張には明確な科学的根拠がありません。 (Lập luận đó không hề có cơ sở khoa học rõ ràng.)"),
    ("格差", "かくさ", "Khoảng cách chênh lệch / phân hóa giàu nghèo [Hán Việt: CÁCH SAI]", "都市と地方の経済格差が問題視されています。 (Sự chênh lệch kinh tế giữa đô thị và nông thôn đang bị coi là một vấn đề nghiêm trọng.)"),
    ("拠点", "きょてん", "Căn cứ địa / cứ điểm chi nhánh [Hán Việt: CỨ ĐIỂM]", "アジア市場の拠点として支社を設立しました。 (Chúng tôi đã thành lập chi nhánh làm cứ điểm cho thị trường Châu Á.)"),
    ("是正", "ぜせい", "Điều chỉnh / sửa chữa cho đúng đắn [Hán Việt: THỊ CHÍNH]", "不公平な労働条件を是正すべきです。 (Cần phải điều chỉnh lại những điều kiện lao động bất công.)"),
    ("推移", "すいい", "Biến động / chuyển biến theo thời gian [Hán Việt: THÔI DI]", "過去５年間の株価の推移をグラフにまとめました。 (Tôi đã tổng hợp chuyển biến giá cổ phiếu trong 5 năm qua thành biểu đồ.)"),
    ("緩和", "かんわ", "Nới lỏng / giảm bớt căng thẳng [Hán Việt: HOÃN HÒA]", "交通渋滞を緩和するためのバイパスが開通しました。 (Đường tránh nhằm giảm bớt ùn tắc giao thông đã được thông xe.)"),
    ("損なう", "そこなう", "Làm tổn hại / làm hỏng bầu không khí [Động từ nhóm 1]", "不用意な発言が信頼を損なうことになります。 (Một phát ngôn thiếu cẩn trọng sẽ làm tổn hại đến niềm tin.)"),
    ("免れる", "まぬかれる", "Tránh khỏi / thoát khỏi trách nhiệm tai họa [Động từ nhóm 2]", "奇跡的に大事故から命の危険を免れました。 (Thật kỳ diệu là anh ấy đã thoát khỏi nguy hiểm tính mạng từ vụ tai nạn lớn.)"),
    ("携わる", "たずさわる", "Tham gia vào / làm việc liên quan đến [Động từ nhóm 1]", "長年、教育関連の仕事に携わってきました。 (Tôi đã làm việc liên quan đến mảng giáo dục trong nhiều năm.)"),
    ("見込む", "みこむ", "Dự kiến / ước tính / kỳ vọng [Động từ nhóm 1]", "来期はさらなる売上増加を見込んでいます。 (Chúng tôi dự kiến doanh thu sẽ còn tăng trưởng hơn nữa trong kỳ tới.)"),
    ("遮る", "さえぎる", "Chặn ngang / cản trở tầm nhìn hay lời nói [Động từ nhóm 1]", "高いビルが部屋からの海の眺望を遮っています。 (Tòa nhà cao tầng đã che khuất tầm nhìn ra biển từ căn phòng.)"),
    ("促す", "うながす", "Thúc giục / nhắc nhở thực hiện [Động từ nhóm 1]", "未払いの利用者に早急な支払いを促しました。 (Tôi đã nhắc nhở những người dùng chưa thanh toán nhanh chóng nộp tiền.)"),
    ("怠る", "おこたる", "Lơ là / sao nhãng trách nhiệm [Động từ nhóm 1]", "日頃の点検を怠ると重大な事故につながります。 (Nếu lơ là việc kiểm tra thường nhật sẽ dẫn tới tai nạn nghiêm trọng.)"),
    ("培う", "つちかう", "Trau dồi / bồi đắp kỹ năng [Động từ nhóm 1]", "留学生活を通じて豊かな国際感覚を培いました。 (Tôi đã trau dồi nhãn quan quốc tế phong phú qua cuộc sống du học.)"),
    ("覆す", "くつがえす", "Lật ngược tình thế / bác bỏ phán quyết [Động từ nhóm 1]", "新証拠の発見により従来の定説が覆されました。 (Việc phát hiện chứng cứ mới đã lật ngược giả thuyết truyền thống bấy lâu nay.)"),
    ("施す", "ほどこす", "Thi hành / áp dụng / ban phát [Động từ nhóm 1]", "最新のセキュリティ対策を施したシステムです。 (Đây là hệ thống đã được áp dụng các biện pháp bảo mật tối tân nhất.)"),
    ("紛らわしい", "まぎらわしい", "Dễ gây nhầm lẫn / mơ hồ [Tính từ đuôi い]", "似たような名前が多くて非常に紛らわしいです。 (Có quá nhiều tên tương tự nhau nên rất dễ gây nhầm lẫn.)"),
    ("著しい", "いちじるしい", "Đáng kể / rõ rệt / nổi bật [Tính từ đuôi い]", "この分野における技術の進歩は著しいです。 (Sự tiến bộ của công nghệ trong lĩnh vực này rất rõ rệt.)"),
    ("煩わしい", "わずらわしい", "Phiền hà / rắc rối phức tạp [Tính từ đuôi い]", "煩わしい手続きをオンラインで簡素化しました。 (Các thủ tục phiền hà đã được đơn giản hóa trực tuyến.)"),
    ("乏しい", "とぼしい", "Nghèo nàn / thiếu thốn kinh nghiệm [Tính từ đuôi い]", "彼は実務経験が乏しいが意欲は非常に高いです。 (Anh ấy tuy thiếu kinh nghiệm thực tế nhưng tinh thần làm việc rất cao.)"),
    ("綿密", "めんみつ", "Tỉ mỉ / chi tiết cẩn thận [Tính từ đuôi な]", "綿密な計画を立ててからプロジェクトを開始します。 (Chúng tôi sẽ lập kế hoạch thật tỉ mỉ rồi mới bắt đầu dự án.)"),
    ("妥当", "だとう", "Thích đáng / hợp lý thỏa đáng [Tính từ đuôi な]", "この品質であれば提示された価格は妥当です。 (Với chất lượng này thì mức giá đưa ra là hoàn toàn thích đáng.)"),
    ("顕著", "けんちょ", "Hiện rõ / nổi bật rõ rệt [Tính từ đuôi な]", "少子高齢化の影響が地方で顕著に現れています。 (Ảnh hưởng của già hóa dân số đang hiện rõ rệt ở các vùng nông thôn.)"),
    ("迅速", "じんそく", "Nhanh chóng / mau lẹ kịp thời [Tính từ đuôi な]", "お客様の問い合わせに対して迅速に対応します。 (Chúng tôi sẽ phản hồi nhanh chóng đối với thắc mắc của khách hàng.)"),
    ("画期的", "かっきてき", "Mang tính bước ngoặt / đột phá lịch sử [Tính từ đuôi な]", "今回の発見は医学界における画期的な成果です。 (Phát hiện lần này là một thành tựu mang tính bước ngoặt trong y học.)"),
    ("安易", "あんい", "Dễ dãi / tùy tiện qua loa [Tính từ đuôi な]", "安易な判断を下すと後で後悔することになります。 (Nếu đưa ra phán đoán tùy tiện thì sau này sẽ phải hối hận.)"),
    ("抜本的", "ばっぽんてき", "Triệt để / tận gốc rễ [Tính từ đuôi な]", "組織の赤字を解消するために抜本的な改革が必要です。 (Cần có một cuộc cải cách triệt để để xóa bỏ tình trạng thua lỗ của tổ chức.)"),
    ("柔軟", "じゅうなん", "Mềm dẻo / linh hoạt ứng biến [Tính từ đuôi な]", "状況の変化に応じて柔軟に対応してください。 (Hãy ứng biến linh hoạt tùy theo sự thay đổi của tình huống.)"),
    ("一律", "いちりつ", "Đồng loạt / ngang bằng như nhau [Tính từ đuôi な]", "全社員に一律で特別手当が支給されました。 (Trợ cấp đặc biệt đã được chi trả đồng loạt cho toàn thể nhân viên.)")
]

deck_jlpt_n2 = {
    "name": "Từ Vựng JLPT N2 Thiết Yếu - Động Từ & Danh Từ Nâng Cao",
    "description": "50 từ vựng và ngữ cố định JLPT N2 then chốt nhất giúp bứt phá điểm từ vựng (Chishiki) và đọc hiểu (Dokkai) kỳ thi năng lực tiếng Nhật.",
    "source_language": "ja",
    "target_language": "vi",
    "category": "jlpt_n2",
    "tags": ["jlpt", "n2", "japanese", "advanced", "kanji"],
    "image_path": COVER_N2_DST if os.path.exists(COVER_N2_DST) else None,
    "front_fields": ["word", "phonetic"],
    "back_fields": ["meaning", "example"],
    "cards": []
}

for front, phonetic, back, ex in jlpt_n2_cards_raw:
    deck_jlpt_n2["cards"].append({
        "front": front,
        "front_phonetic": phonetic,
        "back": back,
        "examples": [ex],
        "tags": ["jlpt", "n2"]
    })

# -------------------------------------------------------------
# 2. DECK 2: JLPT N4 - Đời Sống & Giao Tiếp Đỗ N4
# -------------------------------------------------------------
jlpt_n4_cards_raw = [
    ("お見舞い", "おみまい", "Thăm người ốm / quà thăm bệnh [Hán Việt: KIẾN VŨ]", "入院している友人のところへお見舞いに行きました。 (Tôi đã đi thăm một người bạn đang nằm viện.)"),
    ("お祝い", "おいわい", "Chúc mừng / quà mừng tiệc [Hán Việt: CHÚC]", "結婚のお祝いに素敵な写真立てをプレゼントしました。 (Tôi đã tặng chiếc khung ảnh xinh xắn làm quà mừng đám cưới.)"),
    ("お礼", "おれい", "Cảm ơn / lời cảm ơn hoặc quà cảm ơn [Hán Việt: LỄ]", "手伝ってくれたお礼に美味しいお菓子を渡しました。 (Tôi đã gửi tặng bánh kẹo ngon để cảm ơn anh ấy vì đã giúp đỡ.)"),
    ("会場", "かいじょう", "Hội trường tổ chức sự kiện [Hán Việt: HỘI TRƯỜNG]", "コンサートの会場には大勢のファンが集まりました。 (Tại hội trường buổi hòa nhạc rất đông người hâm mộ đã tụ họp.)"),
    ("機会", "きかい", "Cơ hội / thời cơ tốt [Hán Việt: KI HỘI]", "また日本へ行く機会があれば京都を訪れたいです。 (Nếu lại có cơ hội sang Nhật Bản tôi rất muốn đến thăm Kyoto.)"),
    ("規則", "きそく", "Quy tắc / nội quy chung [Hán Việt: QUY TẮC]", "寮の規則をしっかり守って共同生活を送りましょう。 (Hãy tuân thủ nghiêm túc nội quy ký túc xá để cùng sinh hoạt.)"),
    ("競争", "きょうそう", "Cạnh tranh / thi đua [Hán Việt: CẠNH TRANH]", "二つの会社の間で激しい販売競争が行われています。 (Giữa hai công ty đang diễn ra cuộc cạnh tranh bán hàng rất khốc liệt.)"),
    ("景色", "けしき", "Phong cảnh thiên nhiên [Hán Việt: CẢNH SẮC]", "ホテルの窓から見える雪山の景色が素晴らしいです。 (Phong cảnh núi tuyết nhìn từ cửa sổ khách sạn thật tuyệt vời.)"),
    ("研究", "けんきゅう", "Nghiên cứu khoa học [Hán Việt: NGHIÊN CỨU]", "大学院で再生可能エネルギーに関する研究をしています。 (Tôi đang nghiên cứu về năng lượng tái tạo tại trường cao học.)"),
    ("講義", "こうぎ", "Bài giảng ở trường đại học [Hán Việt: GIẢNG NGHĨA]", "教授の講義はとても分かりやすく興味深いです。 (Bài giảng của giáo sư rất dễ hiểu và thú vị.)"),
    ("下宿", "げしゅく", "Nhà trọ / ở trọ nhà dân [Hán Việt: HẠ TÚC]", "大学の近くの静かな民家に下宿しています。 (Tôi đang ở trọ tại một ngôi nhà dân yên tĩnh gần trường đại học.)"),
    ("展覧会", "てんらんかい", "Triển lãm nghệ thuật [Hán Việt: TRIỂN LÃM HỘI]", "週末に美術館で開催されている絵画の展覧会へ行きました。 (Cuối tuần tôi đã đến triển lãm tranh đang được tổ chức ở bảo tàng mỹ thuật.)"),
    ("連絡", "れんらく", "Liên lạc / thông báo [Hán Việt: LIÊN LẠC]", "遅れる場合は事前に電話で連絡してください。 (Trường hợp bị trễ, xin hãy gọi điện liên lạc trước.)"),
    ("都合", "つごう", "Điều kiện thời gian / sự tiện lợi [Hán Việt: ĐÔ HỢP]", "明日の午後はご都合はいかがでしょうか。 (Chiều mai anh/chị có tiện thời gian không ạ?)"),
    ("故障", "こしょう", "Hỏng hóc / trục trặc máy móc [Hán Việt: CỐ CHƯỚNG]", "エレベーターが故障中なので階段を使いましょう。 (Thang máy đang bị hỏng nên chúng ta hãy dùng cầu thang bộ nhé.)"),
    ("遠慮", "えんりょ", "Khách khí / ngần ngại [Hán Việt: VIỄN LỰ]", "どうぞ遠慮しないでたくさん召し上がってください。 (Xin đừng khách khí, hãy ăn thật nhiều nhé.)"),
    ("案内", "あんない", "Hướng dẫn / dẫn đường [Hán Việt: ÁN NỘI]", "空港からホテルまで街を案内してくれました。 (Anh ấy đã dẫn đường hướng dẫn tôi từ sân bay về khách sạn.)"),
    ("習慣", "しゅうかん", "Thói quen / tập quán [Hán Việt: TẬP QUÁN]", "毎朝ジョギングをする習慣をつけています。 (Tôi đang rèn thói quen chạy bộ mỗi buổi sáng.)"),
    ("趣味", "しゅみ", "Sở thích cá nhân [Hán Việt: THÚ VỊ]", "私の趣味は休日に写真を撮ることです。 (Sở thích của tôi là chụp ảnh vào những ngày nghỉ.)"),
    ("約束", "やくそく", "Lời hứa / cuộc hẹn [Hán Việt: ƯỚC THÚC]", "友達と週末に映画を見る約束をしました。 (Tôi đã hẹn với bạn cuối tuần cùng đi xem phim.)"),
    ("用事", "ようじ", "Công việc bận / có việc riêng [Hán Việt: DỤNG SỰ]", "今日は急な用事があるので早く帰ります。 (Hôm nay tôi có việc bận đột xuất nên sẽ về sớm.)"),
    ("説明", "せつめい", "Giải thích / thuyết minh [Hán Việt: THUYẾT MINH]", "もう一度わかりやすく説明していただけますか。 (Anh/chị có thể giải thích dễ hiểu lại một lần nữa được không ạ?)"),
    ("招待", "しょうたい", "Mời / chiêu đãi tiệc [Hán Việt: CHIÊU ĐÃI]", "誕生日のパーティーに友達を招待しました。 (Tôi đã mời bạn bè đến dự bữa tiệc sinh nhật.)"),
    ("生活", "せいかつ", "Cuộc sống / sinh hoạt hằng ngày [Hán Việt: SINH HOẠT]", "日本での一人暮らしの生活に慣れましたか。 (Bạn đã quen với cuộc sống một mình tại Nhật Bản chưa?)"),
    ("意見", "いけん", "Ý kiến đóng góp [Hán Việt: Ý KIẾN]", "何か良いアイデアがあれば意見を言ってください。 (Nếu có ý tưởng hay nào xin hãy phát biểu ý kiến.)"),
    ("合格", "ごうかく", "Đỗ kỳ thi / trúng tuyển [Hán Việt: HỢP CÁCH]", "一生懸命勉強してJLPT N4に合格しました。 (Tôi đã nỗ lực học tập chăm chỉ và đỗ kỳ thi JLPT N4.)"),
    ("伝える", "つたえる", "Truyền đạt / nhắn nhủ lại [Động từ nhóm 2]", "田中さんに後でお電話をくださるよう伝えてください。 (Xin hãy nhắn lại với anh Tanaka gọi lại cho tôi sau nhé.)"),
    ("届ける", "とどける", "Giao đến / gửi tận nơi [Động từ nhóm 2]", "荷物を午前のうちに指定の住所へ届けました。 (Tôi đã giao kiện hàng đến địa chỉ chỉ định ngay trong buổi sáng.)"),
    ("片付ける", "かたづける", "Dọn dẹp / thu xếp ngăn nắp [Động từ nhóm 2]", "ご飯を食べ終わったらテーブルを片付けましょう。 (Ăn cơm xong rồi thì cùng dọn dẹp bàn ăn nào.)"),
    ("迎える", "むかえる", "Đón rước ai đó [Động từ nhóm 2]", "成田空港まで両親を車で迎えに行きました。 (Tôi đã lái xe ra sân bay Narita để đón bố mẹ.)"),
    ("建てる", "たてる", "Xây dựng nhà cửa [Động từ nhóm 2]", "将来は緑豊かな郊外に家を建てたいです。 (Trong tương lai tôi muốn xây một ngôi nhà ở vùng ngoại ô ngập tràn cây xanh.)"),
    ("泊まる", "とまる", "Trọ lại / nghỉ lại khách sạn [Động từ nhóm 1]", "京都の有名な温泉旅館に一泊泊まりました。 (Tôi đã nghỉ lại một đêm tại một quán trọ suối nước nóng nổi tiếng ở Kyoto.)"),
    ("運ぶ", "はこぶ", "Vận chuyển / khuân vác [Động từ nhóm 1]", "重いダンボールを二人で力を合わせて運びました。 (Hai người chúng tôi đã hợp sức khuân thùng các-tông nặng.)"),
    ("直す", "なおす", "Sửa chữa đồ hỏng / chỉnh lại lỗi [Động từ nhóm 1]", "壊れた自転車のブレーキを自分で直しました。 (Tôi đã tự tay sửa lại phanh xe đạp bị hỏng.)"),
    ("拾う", "ひろう", "Nhặt được đồ rơi [Động từ nhóm 1]", "道で綺麗なハンカチを拾ったので交番に届けました。 (Tôi nhặt được chiếc khăn tay đẹp trên đường nên đã nộp vào bốt cảnh sát.)"),
    ("払う", "はらう", "Thanh toán / trả tiền [Động từ nhóm 1]", "レジで電子マネーを使って支払いました。 (Tôi đã dùng ví điện tử để thanh toán tại quầy thu ngân.)"),
    ("飾る", "かざる", "Trang trí / bài trí phòng [Động từ nhóm 1]", "部屋の壁に綺麗な絵葉書を飾りました。 (Tôi đã trang trí bưu thiếp tranh đẹp lên tường phòng.)"),
    ("冷やす", "ひやす", "Làm lạnh đồ uống [Động từ nhóm 1]", "スイカを冷蔵庫でよく冷やしてから食べましょう。 (Hãy để dưa hấu vào tủ lạnh làm thật mát rồi cùng ăn nhé.)"),
    ("戻す", "もどす", "Để lại chỗ cũ / quay trở lại [Động từ nhóm 1]", "使ったハサミは引き出しの元の場所に戻してください。 (Cây kéo dùng xong xin hãy để lại đúng vị trí cũ trong ngăn kéo.)"),
    ("間に合う", "まにあう", "Kịp giờ hẹn / kịp tàu [Động từ nhóm 1]", "走って駅に向かったので始発電車に間に合いました。 (Vì chạy vội ra ga nên tôi đã kịp chuyến tàu đầu tiên.)"),
    ("急ぐ", "いそぐ", "Vội vã / khẩn trương [Động từ nhóm 1]", "時間がありませんから少し急いで歩きましょう。 (Không còn thời gian nữa nên chúng ta hãy đi nhanh một chút nhé.)"),
    ("役に立つ", "やくにたつ", "Có ích / hữu dụng [Động từ nhóm 1]", "この辞書アプリは日本語の勉強にとても役に立ちます。 (Ứng dụng từ điển này rất hữu ích cho việc học tiếng Nhật.)"),
    ("足りる", "たりる", "Đủ số lượng [Động từ nhóm 2]", "パーティーの料理は全員分で十分に足りますか。 (Thức ăn cho bữa tiệc có đủ cho tất cả mọi người không?)"),
    ("乗り換える", "のりかえる", "Chuyển tàu / đổi xe [Động từ nhóm 2]", "新宿駅で山手線から中央線に乗り換えました。 (Tôi đã chuyển từ tuyến Yamanote sang tuyến Chuo tại ga Shinjuku.)"),
    ("交番", "こうばん", "Bốt cảnh sát / đồn công an [Hán Việt: GIAO PHIÊN]", "道に迷ったら近くの交番で道を聞いてみましょう。 (Nếu bị lạc đường hãy hỏi đường ở bốt cảnh sát gần đó nhé.)"),
    ("調べる", "しらべる", "Tra cứu / tìm hiểu thông tin [Động từ nhóm 2]", "分からない言葉があったら辞書で調べてみましょう。 (Nếu có từ nào không hiểu thì hãy thử tra từ điển xem sao nhé.)"),
    ("優しい", "やさしい", "Hiền lành / dịu dàng tốt bụng [Tính từ đuôi い]", "困っているときに親切で優しい人に助けられました。 (Lúc gặp khó khăn tôi đã được một người tốt bụng và hiền lành giúp đỡ.)"),
    ("安心", "あんしん", "Yên tâm / an tâm [Hán Việt: AN TÂM]", "無事に試験が終わってホッと安心しました。 (Kỳ thi kết thúc suôn sẻ tôi đã thở phào yên tâm.)"),
    ("交差点", "こうさてん", "Ngã tư đường [Hán Việt: GIAO SAI ĐIỂM]", "この交差点は交通量が多いので気をつけて渡りましょう。 (Ngã tư này lượng xe cộ rất đông nên hãy chú ý khi qua đường nhé.)"),
    ("残念", "ざんねん", "Đáng tiếc / tiếc nuối [Tính từ đuôi な]", "楽しみにしていた旅行が雨で中止になって残念です。 (Chuyến du lịch mong đợi bị hủy vì mưa thật là đáng tiếc.)")
]

deck_jlpt_n4 = {
    "name": "Từ Vựng JLPT N4 Trọng Tâm - Đời Sống & Giao Tiếp",
    "description": "Tuyển tập 50 từ vựng và mẫu câu hội thoại JLPT N4 cốt lõi, bao quát đời sống thường nhật, thói quen và công việc giúp bạn tự tin đỗ chứng chỉ N4.",
    "source_language": "ja",
    "target_language": "vi",
    "category": "jlpt_n4",
    "tags": ["jlpt", "n4", "japanese", "beginner", "grammar"],
    "image_path": COVER_N4_DST if os.path.exists(COVER_N4_DST) else None,
    "front_fields": ["word", "phonetic"],
    "back_fields": ["meaning", "example"],
    "cards": []
}

for front, phonetic, back, ex in jlpt_n4_cards_raw:
    deck_jlpt_n4["cards"].append({
        "front": front,
        "front_phonetic": phonetic,
        "back": back,
        "examples": [ex],
        "tags": ["jlpt", "n4"]
    })

def main():
    reg = load_registry()
    print("[*] Kiểm tra trùng lặp từ vựng tiếng Nhật...")
    n2_words = [c["front"] for c in deck_jlpt_n2["cards"]]
    n4_words = [c["front"] for c in deck_jlpt_n4["cards"]]
    
    dup_n2, new_n2 = check_words("ja", n2_words, reg)
    dup_n4, new_n4 = check_words("ja", n4_words, reg)
    
    print(f"  - JLPT N2: {len(new_n2)}/{len(n2_words)} từ mới (Trùng: {len(dup_n2)})")
    if dup_n2:
        print(f"    Trùng: {list(dup_n2.keys())}")
        
    print(f"  - JLPT N4: {len(new_n4)}/{len(n4_words)} từ mới (Trùng: {len(dup_n4)})")
    if dup_n4:
        print(f"    Trùng: {list(dup_n4.keys())}")

    out_n2 = os.path.join(TMP_DIR, "jlpt_n2_core.json")
    out_n4 = os.path.join(TMP_DIR, "jlpt_n4_essential.json")

    with open(out_n2, "w", encoding="utf-8") as f:
        json.dump({"decks": [deck_jlpt_n2]}, f, ensure_ascii=False, indent=2)
    print(f"[+] Đã lưu JLPT N2 deck: {out_n2}")

    with open(out_n4, "w", encoding="utf-8") as f:
        json.dump({"decks": [deck_jlpt_n4]}, f, ensure_ascii=False, indent=2)
    print(f"[+] Đã lưu JLPT N4 deck: {out_n4}")

if __name__ == "__main__":
    main()
