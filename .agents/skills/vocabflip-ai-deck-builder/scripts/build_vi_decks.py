#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
build_vi_decks.py - Sinh 2 bộ thẻ ôn thi Khung năng lực Tiếng Việt (VPE Bậc 1-2 và Bậc 3-4)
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
COVER_VI_BEG_SRC = r"C:\Users\XEON\.gemini\antigravity-cli\brain\d5e24303-0354-4d5e-a07f-51546191f34d\vpe_beginner_cover_1789821178214.jpg"
COVER_VI_INT_SRC = r"C:\Users\XEON\.gemini\antigravity-cli\brain\d5e24303-0354-4d5e-a07f-51546191f34d\vpe_intermediate_cover_1789821226607.jpg"

COVER_VI_BEG_DST = os.path.join(COVERS_DIR, "vpe_beginner_a1a2.jpg")
COVER_VI_INT_DST = os.path.join(COVERS_DIR, "vpe_intermediate_b1b2.jpg")

if os.path.exists(COVER_VI_BEG_SRC):
    shutil.copy2(COVER_VI_BEG_SRC, COVER_VI_BEG_DST)
if os.path.exists(COVER_VI_INT_SRC):
    shutil.copy2(COVER_VI_INT_SRC, COVER_VI_INT_DST)

# -------------------------------------------------------------
# 1. DECK 1: Ôn Thi Tiếng Việt Sơ Cấp (Bậc 1-2 / A1-A2)
# -------------------------------------------------------------
vpe_beginner_cards_raw = [
    ("xin chào", "/sin caːw˨˩/", "hello / greetings", "Xin chào thầy giáo và các bạn! (Hello teacher and classmates!)"),
    ("cảm ơn", "/kaːm˧˩˧ ʔəːn˧˧/", "thank you", "Cảm ơn bạn rất nhiều vì đã giúp đỡ. (Thank you very much for helping me.)"),
    ("xin lỗi", "/sin caːw˨˩.../", "sorry / excuse me", "Xin lỗi, cho tôi hỏi nhà ga ở đâu? (Excuse me, where is the train station?)"),
    ("tạm biệt", "/taːm˨˩ʔ biət˨˩ʔ/", "goodbye / farewell", "Hẹn gặp lại ngày mai, tạm biệt bạn! (See you tomorrow, goodbye!)"),
    ("hân hạnh", "/hən˧˧ haïŋ˨˩ʔ/", "pleasure (to meet you)", "Rất hân hạnh được làm quen với anh. (Very pleased to make your acquaintance.)"),
    ("gia đình", "/zaː˧˧ dïŋ˨˩/", "family / household", "Gia đình tôi có bốn người. (My family has four people.)"),
    ("bố mẹ", "/ɓo˧˦ mɛ˨˩ʔ/", "parents (father and mother)", "Bố mẹ tôi hiện đang sống ở Hà Nội. (My parents are currently living in Hanoi.)"),
    ("anh chị em", "/ʔaïŋ˧˧ ci˨˩ʔ ʔɛm˧˧/", "siblings (brothers and sisters)", "Bạn có bao nhiêu anh chị em? (How many siblings do you have?)"),
    ("bạn bè", "/ɓaːn˨˩ʔ ɓɛ˨˩/", "friends", "Cuối tuần tôi thường đi uống cà phê với bạn bè. (On weekends I often have coffee with friends.)"),
    ("thầy cô", "/tʰəj˨˩ ko˧˧/", "teachers (male and female)", "Học sinh luôn kính trọng thầy cô giáo. (Students always respect their teachers.)"),
    ("bác sĩ", "/ɓaːk˧˦ si˧˩˧/", "doctor / physician", "Bác sĩ khuyên tôi nên uống nhiều nước ấm. (The doctor advised me to drink plenty of warm water.)"),
    ("kỹ sư", "/ki˧˩˧ ʂɯː˧˧/", "engineer", "Anh trai tôi là kỹ sư phần mềm máy tính. (My older brother is a computer software engineer.)"),
    ("sinh viên", "/ʂïŋ˧˧ viən˧˧/", "university student", "Cô ấy là sinh viên năm thứ hai đại học. (She is a second-year university student.)"),
    ("trường học", "/ʈɨəŋ˨˩ hawk˨˩ʔ/", "school", "Ngôi trường học này rất đẹp và rộng rãi. (This school is very beautiful and spacious.)"),
    ("bệnh viện", "/ɓəjŋ˨˩ʔ viən˨˩ʔ/", "hospital", "Bệnh viện nằm ngay cạnh công viên trung tâm. (The hospital is right next to the central park.)"),
    ("ngân hàng", "/ŋən˧˧ haːŋ˨˩/", "bank", "Tôi cần đến ngân hàng đổi một ít tiền mặt. (I need to go to the bank to exchange some cash.)"),
    ("chợ", "/cəː˨˩ʔ/", "traditional market", "Mẹ tôi đi chợ mua rau tươi mỗi buổi sáng. (My mother goes to the market to buy fresh vegetables every morning.)"),
    ("siêu thị", "/siəw˧˧ tʰi˨˩ʔ/", "supermarket", "Siêu thị này mở cửa từ tám giờ sáng đến mười giờ đêm. (This supermarket is open from 8 AM to 10 PM.)"),
    ("bưu điện", "/ɓiw˧˧ diən˨˩ʔ/", "post office", "Tôi gửi thư chuyển phát nhanh tại bưu điện thành phố. (I sent an express letter at the city post office.)"),
    ("sân bay", "/ʂən˧˧ ɓaj˧˧/", "airport", "Chúng tôi có mặt ở sân bay trước hai tiếng. (We arrived at the airport two hours early.)"),
    ("nhà ga", "/ɲaː˨˩ ɣaː˧˧/", "train station", "Tàu hỏa sẽ khởi hành từ nhà ga lúc bảy giờ tối. (The train will depart from the station at 7 PM.)"),
    ("khách sạn", "/kʰaːk˧˦ ʂaːn˨˩ʔ/", "hotel", "Khách sạn này có tầm nhìn hướng thẳng ra bờ biển. (This hotel has a view facing directly towards the beach.)"),
    ("nhà hàng", "/ɲaː˨˩ haːŋ˨˩/", "restaurant", "Nhà hàng phục vụ rất nhiều món ăn truyền thống Việt Nam. (The restaurant serves many traditional Vietnamese dishes.)"),
    ("món ăn", "/mɔn˧˦ ʔaːn˧˧/", "dish / food", "Phở bò là món ăn yêu thích nhất của tôi. (Beef noodle soup is my most favorite dish.)"),
    ("nước ngọt", "/nɨək˧˦ ŋɔt˨˩ʔ/", "soft drink / beverage", "Bạn muốn uống nước lọc hay nước ngọt? (Do you want to drink plain water or soft drinks?)"),
    ("hoa quả", "/hwaː˧˧ kwaː˧˩˧/", "fruits", "Miền Nam Việt Nam có rất nhiều loại hoa quả nhiệt đới. (Southern Vietnam has many kinds of tropical fruits.)"),
    ("rau củ", "/zaw˧˧ ku˧˩˧/", "vegetables", "Ăn nhiều rau củ xanh rất tốt cho hệ tiêu hóa. (Eating lots of green vegetables is very good for digestion.)"),
    ("bữa sáng", "/ɓɨə˧˦ʔ ʂaːŋ˧˦/", "breakfast", "Tôi thường ăn bánh mì và uống cà phê sữa vào bữa sáng. (I usually eat bread and drink milk coffee for breakfast.)"),
    ("thời gian", "/tʰəːj˨˩ zaːn˧˧/", "time", "Bạn có thời gian rảnh vào chiều thứ Bảy không? (Do you have free time on Saturday afternoon?)"),
    ("ngày mai", "/ŋaj˨˩ maːj˧˧/", "tomorrow", "Ngày mai chúng ta sẽ có một buổi kiểm tra nói tiếng Việt. (Tomorrow we will have a Vietnamese speaking test.)"),
    ("hôm qua", "/hom˧˧ kwaː˧˧/", "yesterday", "Hôm qua trời mưa rất to cả buổi chiều. (Yesterday it rained heavily all afternoon.)"),
    ("tuần sau", "/twən˨˩ ʂaw˧˧/", "next week", "Tuần sau tôi sẽ đi du lịch Đà Nẵng cùng bạn bè. (Next week I will travel to Da Nang with friends.)"),
    ("tháng trước", "/tʰaːŋ˧˦ ʈɨək˧˦/", "last month", "Tháng trước tôi đã vượt qua kỳ thi đánh giá năng lực. (Last month I passed the proficiency exam.)"),
    ("buổi sáng", "/ɓwoj˧˩˧ ʂaːŋ˧˦/", "morning", "Không khí buổi sáng ở công viên thật trong lành. (The morning air in the park is so fresh.)"),
    ("buổi tối", "/ɓwoj˧˩˧ toj˧˦/", "evening / night", "Buổi tối tôi thường đọc sách và nghe nhạc thư giãn. (In the evening I usually read books and listen to music to relax.)"),
    ("thời tiết", "/tʰəːj˨˩ tiət˧˦/", "weather", "Thời tiết mùa thu ở Hà Nội rất dễ chịu. (The autumn weather in Hanoi is very pleasant.)"),
    ("mùa hè", "/muə˨˩ hɛ˨˩/", "summer", "Học sinh được nghỉ học ba tháng vào mùa hè. (Students have three months off school in the summer.)"),
    ("quần áo", "/kwən˨˩ ʔaːw˧˦/", "clothes / garments", "Cửa hàng này bán quần áo thời trang chất lượng cao. (This store sells high-quality fashion clothing.)"),
    ("giá tiền", "/zaː˧˦ tiən˨˩/", "price / cost", "Giá tiền của chiếc áo này là bao nhiêu vậy bạn? (How much is the price of this shirt?)"),
    ("đắt", "/dakt˧˦/", "expensive", "Đồ lưu niệm ở khu du lịch hơi đắt một chút. (Souvenirs in tourist areas are a bit expensive.)"),
    ("rẻ", "/zɛ˧˩˧/", "cheap / affordable", "Đồ ăn đường phố Việt Nam vừa ngon vừa rẻ. (Vietnamese street food is both delicious and cheap.)"),
    ("mua sắm", "/muə˧˧ ʂam˧˦/", "shopping", "Phụ nữ thường thích đi mua sắm vào những ngày cuối tuần. (Women often enjoy going shopping on weekends.)"),
    ("xe buýt", "/sɛ˧˧ ɓwit˧˦/", "public bus", "Đi xe buýt giúp giảm thiểu ùn tắc giao thông đô thị. (Taking the bus helps reduce urban traffic congestion.)"),
    ("xe máy", "/sɛ˧˧ maj˧˦/", "motorbike / scooter", "Xe máy là phương tiện giao thông phổ biến nhất ở Việt Nam. (Motorbikes are the most popular means of transport in Vietnam.)"),
    ("đường phố", "/dɨəŋ˨˩ fo˧˦/", "streets", "Đường phố Hà Nội rực rỡ cờ hoa nhân ngày lễ lớn. (Hanoi streets are brightly decorated with flags and flowers on major holidays.)"),
    ("gần", "/ɣən˨˩/", "near / close by", "Khách sạn của tôi ở rất gần Hồ Hoàn Kiếm. (My hotel is very close to Hoan Kiem Lake.)"),
    ("xa", "/saː˧˧/", "far / distant", "Từ đây đến sân bay quốc tế có xa lắm không? (Is it very far from here to the international airport?)"),
    ("rẽ trái", "/zɛ˧˩˧ ʈaːj˧˦/", "turn left", "Đi thẳng đến ngã tư rồi rẽ trái là tới ngân hàng. (Go straight to the crossroads then turn left to reach the bank.)"),
    ("rẽ phải", "/zɛ˧˩˧ faːj˧˩˧/", "turn right", "Qua khỏi cây cầu, bạn hãy rẽ phải vào đường lớn. (After crossing the bridge, please turn right into the main road.)"),
    ("đi thẳng", "/di˧˧ tʰaːŋ˧˩˧/", "go straight", "Cứ đi thẳng khoảng hai trăm mét nữa bạn sẽ thấy thư viện. (Just go straight for another two hundred meters and you will see the library.)")
]

deck_vpe_beginner = {
    "name": "Từ Vựng Ôn Thi Năng Lực Tiếng Việt Sơ Cấp (Bậc 1-2)",
    "description": "50 từ vựng và mẫu câu giao tiếp cơ bản trọng tâm dành cho người nước ngoài ôn thi Khung năng lực tiếng Việt Bậc 1 và Bậc 2 (tương đương A1-A2).",
    "source_language": "vi",
    "target_language": "en",
    "category": "academic",
    "tags": ["vietnamese", "vpe", "exam", "beginner", "a1-a2"],
    "image_path": COVER_VI_BEG_DST if os.path.exists(COVER_VI_BEG_DST) else None,
    "front_fields": ["word", "phonetic"],
    "back_fields": ["meaning", "example"],
    "cards": []
}

for front, phonetic, back, ex in vpe_beginner_cards_raw:
    deck_vpe_beginner["cards"].append({
        "front": front,
        "front_phonetic": phonetic,
        "back": back,
        "examples": [ex],
        "tags": ["vietnamese", "beginner"]
    })

# -------------------------------------------------------------
# 2. DECK 2: Ôn Thi Tiếng Việt Trung Cấp (Bậc 3-4 / B1-B2)
# -------------------------------------------------------------
vpe_intermediate_cards_raw = [
    ("bản sắc văn hóa", "/ɓaːn˧˩˧ ʂak˧˦ vaːn˧˧ hwaː˧˦/", "cultural identity", "Giữ gìn bản sắc văn hóa dân tộc là nhiệm vụ quan trọng. (Preserving national cultural identity is an important task.)"),
    ("truyền thống", "/ʈwiən˨˩ tʰəwŋ͡m˧˦/", "tradition / customary practice", "Tôn sư trọng đạo là truyền thống tốt đẹp của người Việt. (Respecting teachers is a noble tradition of the Vietnamese people.)"),
    ("phong tục tập quán", "/fawŋ͡m˧˧ tuk˨˩ʔ təp˨˩ʔ kwaːn˧˦/", "customs and habits", "Mỗi vùng miền đều có những phong tục tập quán độc đáo riêng. (Each region has its own unique customs and habits.)"),
    ("di sản", "/zi˧˧ ʂaːn˧˩˧/", "heritage / legacy", "Vịnh Hạ Long được UNESCO công nhận là di sản thiên nhiên thế giới. (Ha Long Bay is recognized by UNESCO as a world natural heritage.)"),
    ("danh lam thắng cảnh", "/zaïŋ˧˧ laːm˧˧ tʰaïŋ˧˦ kaïŋ˧˩˧/", "scenic spots / landscape sights", "Việt Nam có vô số danh lam thắng cảnh làm say đắm lòng người. (Vietnam has countless scenic sights that captivate people's hearts.)"),
    ("lòng hiếu khách", "/lawŋ˨˩ hiəw˧˦ kʰaːk˧˦/", "hospitality / warmth", "Sự thân thiện và lòng hiếu khách của người dân khiến du khách muốn quay lại. (The friendliness and hospitality of locals make visitors want to return.)"),
    ("nghệ thuật dân gian", "/ŋe˨˩ʔ tʰwət˨˩ʔ zən˧˧ zaːn˧˧/", "folk arts", "Múa rối nước là một loại hình nghệ thuật dân gian độc đáo. (Water puppetry is a unique form of folk art.)"),
    ("lễ hội truyền thống", "/le˧˦ʔ hoj˨˩ʔ ʈwiən˨˩ tʰəwŋ͡m˧˦/", "traditional festival", "Lễ hội Đền Hùng thu hút hàng triệu đồng bào về dâng hương mỗi năm. (The Hung Kings Temple Festival attracts millions of pilgrims annually.)"),
    ("tập tục", "/təp˨˩ʔ tuk˨˩ʔ/", "customary practice / convention", "Tục xông đất đầu năm là một tập tục lâu đời vào dịp Tết Nguyên Đán. (First-footing is a long-standing custom during the Lunar New Year.)"),
    ("ẩm thực đường phố", "/ʔəm˧˩˧ tʰɨk˨˩ʔ dɨəŋ˨˩ fo˧˦/", "street food culture", "Ẩm thực đường phố Việt Nam được các tạp chí du lịch quốc tế đánh giá cao. (Vietnamese street food is highly acclaimed by international travel magazines.)"),
    ("bảo vệ môi trường", "/ɓaːw˧˩˧ ve˨˩ʔ moj˧˧ ʈɨəŋ˨˩/", "environmental protection", "Mỗi cá nhân cần nâng cao ý thức bảo vệ môi trường sống. (Each individual needs to raise awareness of environmental protection.)"),
    ("biến đổi khí hậu", "/ɓiən˧˦ doj˧˩˧ kʰi˧˦ həw˨˩ʔ/", "climate change", "Đồng bằng sông Cửu Long đang chịu tác động lớn từ biến đổi khí hậu. (The Mekong Delta is experiencing major impacts from climate change.)"),
    ("phát triển bền vững", "/faːt˧˦ ʈiən˧˩˧ ɓəjn˨˩ vɨŋ˧˦ʔ/", "sustainable development", "Chiến lược phát triển bền vững kết hợp hài hòa kinh tế và xã hội. (The sustainable development strategy harmoniously integrates economy and society.)"),
    ("năng lượng tái tạo", "/naïŋ˧˧ lɨəŋ˨˩ʔ taːj˧˦ taːw˨˩ʔ/", "renewable energy", "Chính phủ khuyến khích đầu tư vào các dự án năng lượng tái tạo. (The government encourages investment in renewable energy projects.)"),
    ("rác thải nhựa", "/zaːk˧˦ tʰaːj˧˩˧ ɲɨə˨˩ʔ/", "plastic waste", "Chiến dịch kêu gọi người tiêu dùng hạn chế sử dụng rác thải nhựa. (The campaign urges consumers to limit the use of plastic waste.)"),
    ("ô nhiễm không khí", "/ʔo˧˧ ɲiəm˧˦ʔ kʰəwŋ͡m˧˧ kʰi˧˦/", "air pollution", "Trồng thêm cây xanh là giải pháp thiết thực giảm ô nhiễm không khí đô thị. (Planting more trees is a practical solution to reduce urban air pollution.)"),
    ("tài nguyên thiên nhiên", "/taːj˨˩ ŋwiən˧˧ tʰiən˧˧ ɲiən˧˧/", "natural resources", "Khai thác hợp lý tài nguyên thiên nhiên là bảo vệ tương lai con em chúng ta. (Rational exploitation of natural resources is protecting the future of our children.)"),
    ("đa dạng sinh học", "/daː˧˧ zaːŋ˨˩ʔ ʂïŋ˧˧ hawk˨˩ʔ/", "biodiversity", "Vườn quốc gia Cúc Phương nổi tiếng với sự phong phú về đa dạng sinh học. (Cuc Phuong National Park is famous for its rich biodiversity.)"),
    ("tiết kiệm năng lượng", "/tiət˧˦ kiəm˨˩ʔ naïŋ˧˧ lɨəŋ˨˩ʔ/", "energy saving", "Tắt các thiết bị điện khi không sử dụng là cách đơn giản để tiết kiệm năng lượng. (Turning off electrical appliances when not in use is a simple way to save energy.)"),
    ("cân bằng sinh thái", "/kən˧˧ ɓaïŋ˨˩ ʂïŋ˧˧ tʰaːj˧˦/", "ecological balance", "Phá rừng bừa bãi sẽ làm phá vỡ sự cân bằng sinh thái của tự nhiên. (Indiscriminate deforestation disrupts the ecological balance of nature.)"),
    ("hội nhập quốc tế", "/hoj˨˩ʔ ɲəp˨˩ʔ kwək˧˦ te˧˦/", "international integration", "Việt Nam ngày càng chủ động và tích cực trong tiến trình hội nhập quốc tế. (Vietnam is increasingly proactive and positive in international integration.)"),
    ("tăng trưởng kinh tế", "/taïŋ˧˧ ʈɨəŋ˧˩˧ kïŋ˧˧ te˧˦/", "economic growth", "Đổi mới sáng tạo là động lực then chốt thúc đẩy tăng trưởng kinh tế. (Innovation is the key driving force behind economic growth.)"),
    ("chuyển đổi số", "/cwiən˧˩˧ doj˧˩˧ ʂo˧˦/", "digital transformation", "Chuyển đổi số mang lại nhiều tiện ích vượt trội cho thủ tục hành chính công. (Digital transformation brings outstanding benefits to public administrative procedures.)"),
    ("thu hút đầu tư", "/tʰu˧˧ hut˧˦ dəw˨˩ tɨː˧˧/", "attracting investment", "Môi trường kinh doanh thông thoáng giúp thu hút đầu tư nước ngoài mạnh mẽ. (An open business environment helps strongly attract foreign investment.)"),
    ("thị trường lao động", "/tʰi˨˩ʔ ʈɨəŋ˨˩ laːw˧˧ dəwŋ͡m˨˩ʔ/", "labor market", "Thị trường lao động đòi hỏi nguồn nhân lực có trình độ tay nghề cao. (The labor market requires a workforce with high professional skills.)"),
    ("nâng cao chất lượng", "/nəïŋ˧˧ kaːw˧˧ cət˧˦ lɨəŋ˨˩ʔ/", "enhancing quality", "Nhà trường không ngừng nâng cao chất lượng giảng dạy và nghiên cứu. (The school constantly improves the quality of teaching and research.)"),
    ("đổi mới sáng tạo", "/doj˧˩˧ məːj˧˦ ʂaːŋ˧˦ taːw˨˩ʔ/", "innovation and creativity", "Thanh niên là lực lượng xung kích đi đầu trong phong trào đổi mới sáng tạo. (Youth are the vanguard force leading the innovation movement.)"),
    ("cơ hội việc làm", "/kəː˧˧ hoj˨˩ʔ viək˨˩ʔ laːm˨˩/", "employment opportunities", "Khu công nghệ cao mở ra nhiều cơ hội việc làm hấp dẫn cho giới trẻ. (The high-tech park opens up many attractive job opportunities for young people.)"),
    ("doanh nghiệp khởi nghiệp", "/zaïŋ˧˧ ŋiəp˨˩ʔ kʰəːj˧˩˧ ŋiəp˨˩ʔ/", "startup business", "Các chính sách hỗ trợ tài chính tạo đà cho doanh nghiệp khởi nghiệp bứt phá. (Financial support policies create momentum for startup businesses to break through.)"),
    ("thương mại điện tử", "/tʰɨəŋ˧˧ maːj˨˩ʔ diən˨˩ʔ tɨ˧˩˧/", "e-commerce", "Thương mại điện tử phát triển bùng nổ làm thay đổi thói quen mua sắm. (The booming growth of e-commerce has transformed shopping habits.)"),
    ("bình đẳng giới", "/ɓïŋ˨˩ daːŋ˧˩˧ zəːj˧˦/", "gender equality", "Thúc đẩy bình đẳng giới là mục tiêu quan trọng trong tiến bộ xã hội. (Promoting gender equality is an essential goal of social progress.)"),
    ("an sinh xã hội", "/ʔaːn˧˧ ʂïŋ˧˧ saː˧˦ hoj˨˩ʔ/", "social welfare and security", "Hệ thống an sinh xã hội bảo đảm đời sống cho những người yếu thế. (The social security system ensures livelihood for vulnerable groups.)"),
    ("xóa đói giảm nghèo", "/sɔaː˧˦ dɔj˧˦ zaːm˧˩˧ ŋɛw˨˩/", "hunger eradication and poverty alleviation", "Việt Nam đạt được nhiều thành tựu ấn tượng trong công tác xóa đói giảm nghèo. (Vietnam achieved impressive achievements in poverty alleviation.)"),
    ("chăm sóc sức khỏe", "/caːm˧˧ ʂɔk˧˦ ʂɨk˧˦ kʰwɛ˧˩˧/", "healthcare service", "Mạng lưới y tế cơ sở đóng vai trò then chốt trong chăm sóc sức khỏe ban đầu. (The primary healthcare network plays a crucial role in public health.)"),
    ("tuổi thọ trung bình", "/tuj˧˩˧ tʰɔ˨˩ʔ ʈuŋ͡m˧˧ ɓïŋ˨˩/", "average life expectancy", "Tuổi thọ trung bình của người dân ngày càng được cải thiện và nâng cao. (The average life expectancy of citizens is increasingly improving.)"),
    ("trách nhiệm cộng đồng", "/ʈaːk˧˦ ɲiəm˨˩ʔ kəwŋ͡m˨˩ʔ dəwŋ͡m˨˩/", "community responsibility", "Mỗi doanh nghiệp cần thể hiện trách nhiệm cộng đồng thông qua các hoạt động thiện nguyện. (Every business should demonstrate community responsibility through charity.)"),
    ("quyền lợi hợp pháp", "/kwiən˨˩ ləːj˨˩ʔ həːp˨˩ʔ faːp˧˦/", "legitimate rights and interests", "Pháp luật luôn bảo vệ quyền lợi hợp pháp của người lao động. (The law always protects the legitimate rights of workers.)"),
    ("đời sống tinh thần", "/dəːj˨˩ ʂəwŋ͡m˧˦ tïŋ˧˧ tʰən˨˩/", "spiritual and cultural life", "Các hoạt động văn nghệ góp phần làm phong phú thêm đời sống tinh thần của nhân dân. (Artistic activities contribute to enriching people's spiritual life.)"),
    ("giao lưu văn hóa", "/zaːw˧˧ lɨw˧˧ vaːn˧˧ hwaː˧˦/", "cultural exchange", "Chương trình giao lưu văn hóa giúp thắt chặt thêm tình hữu nghị giữa các dân tộc. (Cultural exchange programs help strengthen friendship among nations.)"),
    ("thế hệ trẻ", "/tʰe˧˦ he˨˩ʔ cɛ˧˩˧/", "younger generation", "Thế hệ trẻ ngày nay tự tin, năng động và giàu khát vọng cống hiến. (Today's younger generation is confident, dynamic and ambitious.)"),
    ("phân tích số liệu", "/fən˧˧ tik˧˦ ʂo˧˦ liəw˨˩ʔ/", "data analysis", "Bản báo cáo dựa trên kết quả phân tích số liệu thống kê thực tế. (The report is based on actual statistical data analysis results.)"),
    ("nghiên cứu khoa học", "/ŋiən˧˧ kiw˧˦ kʰwaː˧˧ hawk˨˩ʔ/", "scientific research", "Sinh viên được khuyến khích tham gia các đề tài nghiên cứu khoa học. (Students are encouraged to participate in scientific research topics.)"),
    ("thuyết phục", "/tʰwiət˧˦ fuk˨˩ʔ/", "persuasive / convince", "Lập luận của anh ấy trong buổi tranh biện vô cùng sắc bén và thuyết phục. (His argument in the debate was extremely sharp and persuasive.)"),
    ("quan điểm cá nhân", "/kwaːn˧˧ diəm˧˩˧ kaː˧˧ ɲən˧˧/", "personal perspective / opinion", "Mỗi người có quyền tự do bày tỏ quan điểm cá nhân một cách văn minh. (Everyone has the right to express personal views in a civilized manner.)"),
    ("đánh giá khách quan", "/daïŋ˧˦ zaː˧˦ kʰaːk˧˦ kwaːn˧˧/", "objective evaluation", "Hội đồng chuyên môn đã đưa ra những đánh giá khách quan về dự án. (The professional committee provided objective assessments of the project.)"),
    ("khắc phục hạn chế", "/kʰak˧˦ fuk˨˩ʔ haːn˨˩ʔ ce˧˦/", "overcoming limitations", "Chúng ta cần thẳng thắn nhìn nhận và khắc phục hạn chế trong khâu quản lý. (We need to frankly acknowledge and overcome management limitations.)"),
    ("phát huy tiềm năng", "/faːt˧˦ hwi˧˧ tiəm˨˩ naïŋ˧˧/", "maximizing potential", "Chính sách mới nhằm tạo mọi điều kiện để phát huy tiềm năng kinh tế vùng. (The new policy aims to facilitate maximizing the region's economic potential.)"),
    ("chấp hành quy định", "/cəp˧˦ haïŋ˨˩ kwi˧˧ dïn˨˩ʔ/", "complying with regulations", "Mọi công dân đều có nghĩa vụ chấp hành quy định an toàn giao thông. (Every citizen has an obligation to comply with traffic safety regulations.)"),
    ("nâng cao nhận thức", "/nəïŋ˧˧ kaːw˧˧ ɲən˨˩ʔ tʰɨk˧˦/", "raising awareness", "Các buổi tọa đàm giúp nâng cao nhận thức cộng đồng về bảo vệ di sản. (Seminars help raise public awareness about heritage preservation.)"),
    ("đạt chuẩn quốc gia", "/daːt˨˩ʔ cwən˧˩˧ kwək˧˦ zaː˧˧/", "meeting national standards", "Trường học vừa được công nhận đạt chuẩn quốc gia về cơ sở vật chất. (The school has just been recognized as meeting national facilities standards.)")
]

deck_vpe_intermediate = {
    "name": "Từ Vựng Ôn Thi Năng Lực Tiếng Việt Trung Cấp (Bậc 3-4)",
    "description": "50 từ vựng và thuật ngữ học thuật, văn hóa xã hội nâng cao theo Khung năng lực tiếng Việt Bậc 3-4 (tương đương B1-B2) cho người nước ngoài thi chứng chỉ hoặc làm việc chuyên môn tại Việt Nam.",
    "source_language": "vi",
    "target_language": "en",
    "category": "academic",
    "tags": ["vietnamese", "vpe", "exam", "intermediate", "b1-b2"],
    "image_path": COVER_VI_INT_DST if os.path.exists(COVER_VI_INT_DST) else None,
    "front_fields": ["word", "phonetic"],
    "back_fields": ["meaning", "example"],
    "cards": []
}

for front, phonetic, back, ex in vpe_intermediate_cards_raw:
    deck_vpe_intermediate["cards"].append({
        "front": front,
        "front_phonetic": phonetic,
        "back": back,
        "examples": [ex],
        "tags": ["vietnamese", "intermediate"]
    })

def main():
    reg = load_registry()
    print("[*] Kiểm tra trùng lặp từ vựng tiếng Việt...")
    beg_words = [c["front"] for c in deck_vpe_beginner["cards"]]
    int_words = [c["front"] for c in deck_vpe_intermediate["cards"]]
    
    dup_beg, new_beg = check_words("vi", beg_words, reg)
    dup_int, new_int = check_words("vi", int_words, reg)
    
    print(f"  - VPE Sơ cấp: {len(new_beg)}/{len(beg_words)} từ mới (Trùng: {len(dup_beg)})")
    if dup_beg:
        print(f"    Trùng: {list(dup_beg.keys())}")
        
    print(f"  - VPE Trung cấp: {len(new_int)}/{len(int_words)} từ mới (Trùng: {len(dup_int)})")
    if dup_int:
        print(f"    Trùng: {list(dup_int.keys())}")

    out_beg = os.path.join(TMP_DIR, "vpe_beginner_a1a2.json")
    out_int = os.path.join(TMP_DIR, "vpe_intermediate_b1b2.json")

    with open(out_beg, "w", encoding="utf-8") as f:
        json.dump({"decks": [deck_vpe_beginner]}, f, ensure_ascii=False, indent=2)
    print(f"[+] Đã lưu VPE Sơ cấp deck: {out_beg}")

    with open(out_int, "w", encoding="utf-8") as f:
        json.dump({"decks": [deck_vpe_intermediate]}, f, ensure_ascii=False, indent=2)
    print(f"[+] Đã lưu VPE Trung cấp deck: {out_int}")

if __name__ == "__main__":
    main()
