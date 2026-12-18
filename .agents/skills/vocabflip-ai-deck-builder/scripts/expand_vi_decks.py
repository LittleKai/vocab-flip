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

# ----------------------------------------------------------------------
# 1. Từ Vựng VPE Sơ Cấp (Bậc 1-2 / A1-A2) (F632A6B4) - Thêm 55 từ để đạt 100
# ----------------------------------------------------------------------
VI_BEGINNER_NEW = [
    ("áo dài", "/ʔaːw˧˦ zaːj˨˩/", "traditional Vietnamese tunic dress", "Phụ nữ Việt Nam thường mặc áo dài truyền thống vào dịp lễ Tết. (Vietnamese women often wear traditional ao dai during the Tet holidays.)"),
    ("nón lá", "/nɔn˧˦ laː˧˦/", "conical palm leaf hat", "Chiếc nón lá giúp che mát cho người nông dân dưới nắng hè. (The conical hat provides shade for farmers under the summer sun.)"),
    ("bún chả", "/ɓun˧˦ caː˧˩˧/", "grilled pork meatballs with rice vermicelli", "Bún chả Hà Nội là một món ăn đặc sản vô cùng nổi tiếng. (Hanoi bun cha is an extraordinarily famous specialty dish.)"),
    ("bánh mì", "/ɓaïŋ˧˦ mi˨˩/", "Vietnamese baguette sandwich", "Bánh mì kẹp thịt nướng là bữa sáng nhanh gọn và ngon miệng. (Baguette with grilled meat is a quick and delicious breakfast.)"),
    ("gỏi cuốn", "/ɣɔj˧˩˧ kuən˧˦/", "fresh summer spring rolls with shrimp and herbs", "Gỏi cuốn tôm thịt chấm nước tương đậu phộng rất thanh mát. (Spring rolls with shrimp dipped in peanut sauce are very refreshing.)"),
    ("trà đá", "/ʈaː˨˩ ɗaː˧˦/", "iced tea", "Mọi người hay ngồi uống trà đá vỉa hè để trò chuyện mỗi chiều. (People often sit drinking sidewalk iced tea to chat every afternoon.)"),
    ("mùa xuân", "/muə˨˩ swən˧˧/", "spring season", "Mùa xuân là mùa hoa đào và hoa mai khoe sắc rực rỡ. (Spring is the season when peach and apricot blossoms bloom brilliantly.)"),
    ("mùa hè", "/muə˨˩ hɛ˨˩/", "summer season", "Thời tiết mùa hè ở miền Trung thường rất nắng nóng. (The summer weather in Central Vietnam is usually very hot and sunny.)"),
    ("mùa thu", "/muə˨˩ tʰu˧˧/", "autumn / fall season", "Mùa thu Hà Nội có hương hoa sữa thoang thoảng dịu dàng. (Hanoi autumn has the gentle, lingering scent of milk flowers.)"),
    ("mùa đông", "/muə˨˩ ɗəwŋ͡m˧˧/", "winter season", "Mùa đông miền Bắc có những đợt gió mùa đông bắc se lạnh. (Winter in the North brings chilly northeast monsoon winds.)"),
    ("màu đỏ", "/maːw˨˩ ɗɔ˧˩˧/", "red color", "Màu đỏ tượng trưng cho sự may mắn và hạnh phúc sum vầy. (The red color symbolizes good luck and joyful family reunion.)"),
    ("màu xanh lá", "/maːw˨˩ saïŋ˧˧ laː˧˦/", "green color", "Màu xanh lá cây mang lại cảm giác bình yên gần gũi với thiên nhiên. (The green color brings a sense of peace and closeness to nature.)"),
    ("màu vàng", "/maːw˨˩ vaːŋ˨˩/", "yellow / golden color", "Hoa cúc màu vàng nở rộ khắp vườn báo hiệu Tết đã về. (Yellow chrysanthemums blooming across the garden announce Tet has arrived.)"),
    ("buổi sáng", "/ɓuəj˧˩˧ ʂaːŋ˧˦/", "morning time", "Tôi có thói quen chạy bộ tập thể dục vào buổi sáng sớm. (I have a habit of jogging and exercising early in the morning.)"),
    ("buổi trưa", "/ɓuəj˧˩˧ ʈɨə˧˧/", "noon / midday", "Mọi người thường nghỉ ngơi khoảng ba mươi phút vào buổi trưa. (People usually take a rest for about thirty minutes at noon.)"),
    ("buổi tối", "/ɓuəj˧˩˧ toj˧˦/", "evening / night time", "Cả gia đình quây quần ấm cúng ăn cơm cùng nhau vào buổi tối. (The whole family gathers warmly to eat dinner together in the evening.)"),
    ("hôm qua", "/hom˧˧ kwaː˧˧/", "yesterday", "Hôm qua trời mưa rất to làm ngập một số tuyến phố chính. (Yesterday it rained very hard, flooding several major streets.)"),
    ("hôm nay", "/hom˧˧ naj˧˧/", "today", "Hôm nay là ngày đầu tiên của khóa học tiếng Việt mới. (Today is the very first day of the new Vietnamese language course.)"),
    ("ngày mai", "/ŋaj˨˩ maːj˧˧/", "tomorrow", "Ngày mai chúng tôi sẽ đi tham quan danh thắng vịnh Hạ Long. (Tomorrow we will visit the scenic beauty of Ha Long Bay.)"),
    ("tuần sau", "/tuən˨˩ ʂaw˧˧/", "next week", "Kỳ thi đánh giá năng lực tiếng Việt sẽ diễn ra vào tuần sau. (The Vietnamese proficiency exam will take place next week.)"),
    ("tháng trước", "/tʰaːŋ˧˦ ʈɨək˧˦/", "last month", "Gia đình tôi mới chuyển đến căn hộ chung cư này từ tháng trước. (My family just moved into this apartment last month.)"),
    ("chúc mừng", "/cuk˧˦ mɨŋ˨˩/", "congratulations / celebrate", "Chúc mừng bạn đã xuất sắc thi đỗ chứng chỉ tiếng Việt! (Congratulations on brilliantly passing your Vietnamese certificate exam!)"),
    ("hẹn gặp lại", "/hɛn˨˩ʔ ɣap˨˩ʔ laːj˨˩ʔ/", "see you again", "Chúc chuyến đi tốt lành, hẹn gặp lại bạn vào tháng sau! (Have a safe trip, see you again next month!)"),
    ("chúc ngủ ngon", "/cuk˧˦ ŋu˧˩˧ ŋɔn˧˧/", "good night / sleep tight", "Bây giờ đã khuya rồi, chúc cả nhà ngủ ngon nhé. (It is late now, good night and sleep well, everyone.)"),
    ("bao nhiêu tiền", "/ɓaːw˧˧ ɲiəw˧˧ tiən˨˩/", "how much does it cost?", "Cho tôi hỏi một bát phở bò tái nạm này giá bao nhiêu tiền? (Excuse me, how much does this bowl of beef noodle soup cost?)"),
    ("đắt quá", "/ɗat˧˦ kwaː˧˦/", "too expensive!", "Món đồ này đắt quá, cô có thể giảm giá một chút được không? (This item is too expensive, could you lower the price a little bit?)"),
    ("rẻ hơn", "/rɛ˧˩˧ hən˧˧/", "cheaper", "Có món nào tương tự với mức giá rẻ hơn không ạ? (Is there any similar item with a cheaper price?)"),
    ("ngon miệng", "/ŋɔn˧˧ miəŋ˨˩ʔ/", "delicious / bon appetit", "Chúc quý khách có một bữa tối thật ngon miệng bên người thân! (Wish you a truly delicious dinner with your loved ones!)"),
    ("nước lọc", "/nɨək˧˦ lawk˨˩ʔ/", "plain filtered water", "Cho tôi xin một cốc nước lọc ấm trước khi gọi món. (Please give me a cup of warm filtered water before ordering.)"),
    ("hoa quả", "/hwaː˧˧ kwaː˧˩˧/", "fresh fruits", "Chợ quê bán rất nhiều loại hoa quả tươi ngon theo mùa. (The local countryside market sells many kinds of delicious seasonal fresh fruits.)"),
    ("bưu điện", "/ɓɨw˧˧ ɗiən˨˩ʔ/", "post office", "Bưu điện trung tâm thành phố có kiến trúc Pháp cổ kính. (The central post office features magnificent vintage French architecture.)"),
    ("nhà thuốc", "/ɲaː˨˩ tʰuək˧˦/", "pharmacy / drug store", "Bạn có thể mua khẩu trang y tế và vitamin ở nhà thuốc. (You can buy medical face masks and vitamins at the pharmacy.)"),
    ("rạp chiếu phim", "/raːp˨˩ʔ ciəw˧˦ fɪm˧˧/", "movie theater / cinema", "Tối thứ Bảy chúng tôi cùng nhau đi xem phim ở rạp chiếu phim. (On Saturday evening we went to watch a movie together at the cinema.)"),
    ("công viên", "/kəwŋ͡m˧˧ viən˧˧/", "public park", "Người cao tuổi thường ra công viên tập dưỡng sinh buổi sớm. (Elderly people often go to the park to practice tai chi in the early morning.)"),
    ("siêu thị", "/siəw˧˧ tʰi˨˩ʔ/", "supermarket", "Siêu thị này có đầy đủ các mặt hàng tiêu dùng thiết yếu. (This supermarket has a complete range of essential consumer goods.)"),
    ("sân bay", "/ʂən˧˧ ɓaj˧˧/", "airport terminal", "Xe buýt số 86 chạy thẳng từ ga Hà Nội đến sân bay Nội Bài. (Bus number 86 runs directly from Hanoi railway station to Noi Bai Airport.)"),
    ("bến xe", "/ɓen˧˦ sɛ˧˧/", "bus coach station", "Bến xe miền Đông luôn tấp nập các chuyến xe khách liên tỉnh. (The Eastern Bus Station is always bustling with interprovincial coaches.)"),
    ("xe máy", "/sɛ˧˧ maːj˧˦/", "motorbike / scooter", "Xe máy là phương tiện đi lại phổ biến và linh hoạt nhất tại Việt Nam. (Motorbikes are the most popular and flexible means of transport in Vietnam.)"),
    ("xe đạp", "/sɛ˧˧ ɗaːp˨˩ʔ/", "bicycle", "Đạp xe đạp quanh hồ Tây vào buổi chiều là trải nghiệm rất thú vị. (Riding a bicycle around West Lake in the afternoon is an enjoyable experience.)"),
    ("tàu hỏa", "/taːw˨˩ hwaː˧˩˧/", "railway train", "Tàu hỏa Bắc Nam mang lại cơ hội ngắm nhìn phong cảnh làng quê tuyệt đẹp. (The North-South train provides a great chance to admire beautiful countryside scenery.)"),
    ("vé khứ hồi", "/vɛ˧˦ kʰɨ˧˦ hoj˨˩/", "round-trip ticket", "Mua vé máy bay khứ hồi giúp bạn chủ động thời gian biểu du lịch. (Purchasing a round-trip flight ticket helps you stay proactive with your travel schedule.)"),
    ("hộ chiếu", "/ho˨˩ʔ ciəw˧˦/", "passport", "Cán bộ xuất nhập cảnh kiểm tra kỹ lưỡng hộ chiếu của du khách. (The immigration officer carefully inspects the tourist's passport.)"),
    ("thị thực / visa", "/tʰi˨˩ʔ tʰɨk˨˩ʔ/", "travel entry visa", "Chính phủ Việt Nam đã mở rộng chính sách miễn thị thực cho nhiều nước. (The Vietnamese government has expanded visa exemption policies for many nations.)"),
    ("khách sạn", "/kʰak˧˦ ʂaːn˨˩ʔ/", "hotel accommodation", "Khách sạn ven biển có phòng nghỉ tiện nghi hướng thẳng ra đại dương. (The seaside hotel features comfortable rooms overlooking the ocean.)"),
    ("nhà hàng", "/ɲaː˨˩ haːŋ˨˩/", "restaurant dining venue", "Nhà hàng này chuyên phục vụ các món ăn truyền thống ba miền. (This restaurant specializes in traditional dishes from all three regions.)"),
    ("quán cà phê", "/kwaːn˧˦ kaː˧˧ fe˧˧/", "coffee shop cafe", "Văn hóa cà phê phin vỉa hè là nét đẹp độc đáo của đời sống đô thị. (Sidewalk drip filter coffee culture is a unique beauty of urban life.)"),
    ("đói bụng", "/ɗɔj˧˦ ɓuŋ͡m˧˩˧/", "hungry / starving", "Đi bộ tham quan phố cổ cả buổi sáng làm chúng tôi rất đói bụng. (Walking around the old quarter all morning made us very hungry.)"),
    ("khát nước", "/kʰaːt˧˦ nɨək˧˦/", "thirsty", "Thời tiết oi bức khiến mọi người nhanh chóng cảm thấy khát nước. (The sweltering weather makes people quickly feel thirsty.)"),
    ("mệt mỏi", "/met˨˩ʔ mɔj˧˩˧/", "tired / fatigued", "Sau một chuyến bay dài qua nhiều múi giờ, cơ thể khá mệt mỏi. (After a long-haul flight across multiple time zones, the body is quite fatigued.)"),
    ("vui vẻ", "/vuj˧˧ vɛ˧˩˧/", "happy / cheerful", "Mọi người đều cảm thấy vui vẻ và ấm áp trong buổi họp mặt tất niên. (Everyone felt happy and warm during the year-end reunion gathering.)"),
    ("hạnh phúc", "/haïŋ˨˩ʔ fuk˧˦/", "blissful / happiness", "Gia đình sum vầy bình an là điều hạnh phúc nhất của mỗi con người. (Peaceful family togetherness is the most blissful thing for every person.)"),
    ("sức khỏe", "/ʂɨk˧˦ kʰwɛ˧˩˧/", "physical health and well-being", "Tập thể dục đều đặn và ngủ đủ giấc rất có lợi cho sức khỏe lâu dài. (Regular exercise and enough sleep are immensely beneficial for long-term health.)"),
    ("bác sĩ gia đình", "/ɓaːk˧˦ si˧˩˧ zaː˧˧ ɗïŋ˨˩/", "family doctor physician", "Bác sĩ gia đình theo dõi sát sao hồ sơ bệnh án của từng thành viên. (The family doctor closely monitors the medical records of each member.)"),
    ("y tá", "/ʔi˧˧ taː˧˦/", "nurse practitioner", "Các y tá túc trực ngày đêm để chăm sóc bệnh nhân chu đáo. (Nurses stay on duty day and night to take attentive care of patients.)"),
    ("thuốc cảm", "/tʰuək˧˦ kaːm˧˩˧/", "cold medicine tablets", "Dược sĩ bán cho tôi một vỉ thuốc cảm và dặn uống sau bữa ăn. (The pharmacist sold me a strip of cold medicine and instructed me to take it after meals.)")
]

# ----------------------------------------------------------------------
# 2. Từ Vựng VPE Trung Cấp (Bậc 3-4 / B1-B2) (98A6F41F) - Thêm 55 từ để đạt 100
# ----------------------------------------------------------------------
VI_INTERMEDIATE_NEW = [
    ("di sản thế giới", "/zi˧˧ ʂaːn˧˩˧ tʰe˧˦ zəːj˧˦/", "world cultural/natural heritage site", "Quần thể danh thắng Tràng An được UNESCO vinh danh là di sản thế giới hỗn hợp. (Trang An Scenic Landscape Complex was inscribed by UNESCO as a mixed world heritage site.)"),
    ("không gian văn hóa", "/kʰəwŋ͡m˧˧ zaːn˧˧ vaŋ˧˧ hwaː˧˦/", "cultural space", "Không gian văn hóa cồng chiêng Tây Nguyên là kiệt tác truyền khẩu phi vật thể. (The cultural space of Gong in the Central Highlands is an intangible oral masterpiece.)"),
    ("thuần phong mỹ tục", "/tʰwən˨˩ fəwŋ͡m˧˧ mi˧˩˧ tuk˨˩ʔ/", "good fine customs and traditional morals", "Giữ gìn thuần phong mỹ tục là trách nhiệm thiêng liêng của thế hệ trẻ hôm nay. (Preserving fine customs and traditional morals is a sacred responsibility of youth today.)"),
    ("lòng hiếu thảo", "/lawŋ˨˩ hiəw˧˦ tʰaːw˧˩˧/", "filial piety towards parents", "Lòng hiếu thảo với cha mẹ là đạo lý làm người cao quý của dân tộc ta. (Filial piety towards parents is a noble moral principle of our nation.)"),
    ("tôn sư trọng đạo", "/ton˧˧ ʂɨ˧˧ ʈawŋ͡m˨˩ʔ ɗaːw˨˩ʔ/", "respect for teachers and morality", "Truyền thống tôn sư trọng đạo luôn được khắc ghi sâu đậm trong tâm thức người Việt. (The tradition of respecting teachers and morality is deeply engraved in Vietnamese mindset.)"),
    ("đoàn kết cộng đồng", "/ɗwaːn˨˩ ket˧˦ kəwŋ͡m˨˩ʔ ɗəwŋ͡m˨˩/", "community solidarity and unity", "Tinh thần đoàn kết cộng đồng đã giúp nhân dân vượt qua bao cơn bão lũ lịch sử. (The spirit of community solidarity helped people overcome many historic storms and floods.)"),
    ("uống nước nhớ nguồn", "/ʔuəŋ˧˦ nɨək˧˦ ɲəː˧˦ ŋuən˨˩/", "when drinking water, remember its source (gratitude)", "Đạo lý uống nước nhớ nguồn nhắc nhở hậu thế đời đời tri ân các anh hùng liệt sĩ. (The moral principle of remembering the source reminds future generations to show gratitude to fallen heroes.)"),
    ("lá lành đùm lá rách", "/laː˧˦ laïŋ˨˩ ɗum˨˩ laː˧˦ rac˧˦/", "the good leaf covers the torn leaf (mutual aid)", "Tinh thần lá lành đùm lá rách thể hiện nghĩa đồng bào cao cả khi gặp hoạn nạn. (The spirit of mutual aid demonstrates noble compatriots' affection in times of adversity.)"),
    ("kinh tế số", "/kɪn˧˧ te˧˦ ʂo˧˦/", "digital economy", "Phát triển kinh tế số và xã hội số là động lực bứt phá tăng trưởng quốc gia. (Developing the digital economy and digital society is a breakthrough driver for national growth.)"),
    ("thương mại điện tử", "/tʰɨəŋ˧˧ maːj˨˩ʔ ɗiən˨˩ʔ tɨ˧˩˧/", "e-commerce industry", "Thương mại điện tử bùng nổ mang đến thói quen mua sắm tiện lợi cho người tiêu dùng. (The boom in e-commerce brings convenient shopping habits to consumers.)"),
    ("chính phủ điện tử", "/cɪŋ˧˦ fu˧˩˧ ɗiən˨˩ʔ tɨ˧˩˧/", "e-government platform", "Xây dựng chính phủ điện tử giúp nâng cao tính minh bạch và tinh giản thủ tục hành chính. (Building e-government elevates transparency and streamlines administrative procedures.)"),
    ("cải cách hành chính", "/kaːj˧˩˧ kax˧˦ haïŋ˨˩ cɪŋ˧˦/", "administrative reform", "Đẩy mạnh cải cách hành chính nhằm tạo thuận lợi tối đa cho doanh nghiệp và người dân. (Accelerating administrative reform aims to facilitate maximum convenience for enterprises and citizens.)"),
    ("môi trường đầu tư", "/moj˧˧ ʈɨəŋ˨˩ ɗəw˧˧ tɨ˧˧/", "business and investment environment", "Việt Nam không ngừng hoàn thiện thể chế để kiến tạo môi trường đầu tư thông thoáng. (Vietnam continually refines institutions to create an open investment environment.)"),
    ("hội nhập quốc tế", "/hoj˨˩ʔ ɲap˨˩ʔ kwək˧˦ te˧˦/", "international integration", "Chủ động và tích cực hội nhập quốc tế toàn diện, sâu rộng trên mọi lĩnh vực. (Proactively and actively pursuing comprehensive, deep international integration across all spheres.)"),
    ("đối tác chiến lược", "/ɗoj˧˦ taːk˧˦ ciən˧˦ lɨək˨˩ʔ/", "strategic partner", "Hai quốc gia đã chính thức nâng cấp quan hệ song phương lên Đối tác Chiến lược Toàn diện. (The two nations officially elevated bilateral ties to a Comprehensive Strategic Partnership.)"),
    ("thỏa thuận thương mại", "/tʰwaː˧˩˧ tʰwən˨˩ʔ tʰɨəŋ˧˧ maːj˨˩ʔ/", "free trade agreement", "Các hiệp định thương mại tự do thế hệ mới mở rộng cánh cửa xuất khẩu cho nông sản. (New-generation free trade agreements open wide export doors for agricultural produce.)"),
    ("chuỗi giá trị toàn cầu", "/cuəj˧˦ zaː˧˦ ci˨˩ʔ twaːn˨˩ kəw˨˩/", "global value chain", "Doanh nghiệp trong nước nỗ lực tham gia sâu hơn vào chuỗi giá trị toàn cầu. (Domestic firms strive to participate more deeply in the global value chain.)"),
    ("năng lực cạnh tranh", "/naŋ˧˧ lɨk˨˩ʔ kaïŋ˨˩ʔ ʈaïŋ˧˧/", "competitiveness / competitive edge", "Nâng cao năng lực cạnh tranh quốc gia là đòi hỏi cấp bách trong thời kỳ mở cửa. (Elevating national competitiveness is an urgent demand during the opening-up era.)"),
    ("chuyển đổi số", "/cwiən˧˩˧ ɗoj˧˩˧ ʂo˧˦/", "digital transformation", "Chuyển đổi số toàn diện trong giáo dục giúp học sinh tiếp cận kho tri thức toàn cầu. (Comprehensive digital transformation in education helps students access global knowledge repositories.)"),
    ("trí tuệ nhân tạo", "/ci˧˦ twe˨˩ʔ ɲən˧˧ taːw˨˩ʔ/", "artificial intelligence (AI)", "Ứng dụng trí tuệ nhân tạo trong y tế hỗ trợ bác sĩ chẩn đoán hình ảnh chính xác hơn. (Applying artificial intelligence in healthcare assists doctors with more accurate imaging diagnosis.)"),
    ("năng lượng tái tạo", "/naŋ˧˧ lɨəŋ˨˩ʔ taːj˧˦ taːw˨˩ʔ/", "renewable green energy", "Phát triển năng lượng tái tạo như điện gió và điện mặt trời để bảo vệ khí hậu. (Developing renewable energy such as wind and solar power to protect the climate.)"),
    ("phát thải ròng bằng không", "/fat˧˦ tʰaːj˧˩˧ rawŋ˨˩ ɓaŋ˨˩ kʰəwŋ͡m˧˧/", "net-zero emissions", "Cam kết mạnh mẽ đạt mức phát thải ròng bằng không vào năm 2050 tại hội nghị COP26. (Strong commitment to achieving net-zero emissions by 2050 at the COP26 summit.)"),
    ("kinh tế tuần hoàn", "/kɪn˧˧ te˧˦ twən˨˩ hwaːn˨˩/", "circular economy model", "Mô hình kinh tế tuần hoàn giúp biến rác thải thành tài nguyên tái sử dụng quý giá. (The circular economy model turns waste into valuable reusable resources.)"),
    ("rác thải nhựa", "/zak˧˦ tʰaːj˧˩˧ ɲɨə˨˩ʔ/", "plastic waste pollution", "Phong trào chống rác thải nhựa đại dương nhận được sự hưởng ứng rộng rãi từ cộng đồng. (The campaign against ocean plastic waste has received widespread community response.)"),
    ("bảo tồn đa dạng sinh học", "/ɓaːw˧˩˧ ton˨˩ ɗaː˧˧ zaːŋ˨˩ʔ ʂïŋ˧˧ hawk˨˩ʔ/", "biodiversity conservation", "Thành lập các khu bảo tồn thiên nhiên nhằm bảo tồn đa dạng sinh học quý hiếm. (Establishing nature reserves aims to conserve precious and rare biodiversity.)"),
    ("biến đổi khí hậu", "/ɓiən˧˦ ɗoj˧˩˧ kʰi˧˦ həw˨˩ʔ/", "climate change crisis", "Biến đổi khí hậu gây ra hiện tượng xâm nhập mặn nghiêm trọng ở đồng bằng sông Cửu Long. (Climate change causes severe saltwater intrusion in the Mekong Delta.)"),
    ("xâm nhập mặn", "/səm˧˧ ɲap˨˩ʔ maŋ˨˩ʔ/", "saltwater intrusion in agriculture", "Xâm nhập mặn kéo dài ảnh hưởng nặng nề đến mùa màng và nước sinh hoạt của bà con. (Prolonged saltwater intrusion severely affects crops and domestic water supply of residents.)"),
    ("sạt lở bờ sông", "/ʂat˨˩ʔ ləː˧˩˧ ɓəː˨˩ ʂəwŋ͡m˧˧/", "riverbank erosion and landslides", "Chính quyền địa phương khẩn trương di dời các hộ dân khỏi vùng có nguy cơ sạt lở bờ sông. (Local authorities urgently relocate households from riverbank landslide risk zones.)"),
    ("an ninh lương thực", "/ʔaːn˧˧ nïŋ˧˧ lɨəŋ˧˧ tʰɨk˨˩ʔ/", "national food security", "Việt Nam tự hào đóng vai trò quan trọng trong việc bảo đảm an ninh lương thực thế giới. (Vietnam proudly plays an important role in securing world food security.)"),
    ("nông nghiệp hữu cơ", "/nəwŋ͡m˧˧ ŋiəp˨˩ʔ hɨw˧˩˧ kəː˧˧/", "organic ecological farming", "Mô hình canh tác nông nghiệp hữu cơ mang lại nông sản an toàn cho người tiêu dùng. (Organic farming cultivation models yield safe agricultural products for consumers.)"),
    ("an sinh xã hội", "/ʔaːn˧˧ ʂïŋ˧˧ saː˧˦ hoj˨˩ʔ/", "social welfare and safety net", "Chính sách an sinh xã hội phải bảo đảm không để bất kỳ người dân nghèo nào bị bỏ lại phía sau. (Social welfare policies must ensure that no poor citizens are left behind.)"),
    ("xóa đói giảm nghèo", "/swaː˧˦ ɗɔj˧˦ zaːm˧˩˧ ŋɛw˨˩/", "poverty eradication and alleviation", "Thành tựu xóa đói giảm nghèo của Việt Nam được cộng đồng quốc tế đánh giá rất cao. (Vietnam's achievements in poverty eradication are highly appreciated internationally.)"),
    ("bình đẳng giới", "/ɓïŋ˨˩ ɗaŋ˧˩˧ zəːj˧˦/", "gender equality and women empowerment", "Thúc đẩy bình đẳng giới tạo điều kiện cho phụ nữ phát huy trọn vẹn tiềm năng lãnh đạo. (Promoting gender equality creates conditions for women to fully unleash leadership potentials.)"),
    ("quyền trẻ em", "/kwiən˨˩ cɛ˧˩˧ ʔɛm˧˧/", "children's human rights", "Bảo vệ và chăm sóc quyền trẻ em là trách nhiệm cao cả của toàn xã hội. (Protecting and caring for children's rights is a noble responsibility of the entire society.)"),
    ("chăm sóc y tế", "/cam˧˧ ʂawk˧˦ ʔi˧˧ te˧˦/", "medical healthcare delivery", "Nâng cao chất lượng dịch vụ chăm sóc y tế tại các trạm xá vùng sâu vùng xa. (Elevating healthcare delivery quality at medical stations in remote regions.)"),
    ("bảo hiểm y tế toàn dân", "/ɓaːw˧˩˧ hiəm˧˩˧ ʔi˧˧ te˧˦ twaːn˨˩ zən˧˧/", "universal health insurance coverage", "Tỷ lệ bao phủ bảo hiểm y tế toàn dân đã vượt chỉ tiêu đề ra của Quốc hội. (The universal health insurance coverage rate has surpassed the target set by the National Assembly.)"),
    ("giáo dục đại học", "/zaːw˧˦ zuk˨˩ʔ ɗaːj˨˩ʔ hawk˨˩ʔ/", "higher university education", "Tự chủ giáo dục đại học giúp các trường nâng cao chất lượng đào tạo và nghiên cứu. (University autonomy helps tertiary institutions elevate training and research quality.)"),
    ("đổi mới sáng tạo", "/ɗoj˧˩˧ məːj˧˦ ʂaːŋ˧˦ taːw˨˩ʔ/", "creative innovation and invention", "Hệ sinh thái khởi nghiệp đổi mới sáng tạo thu hút mạnh mẽ các quỹ đầu tư mạo hiểm. (The creative innovation startup ecosystem strongly attracts venture capital funds.)"),
    ("nghiên cứu khoa học", "/ŋiən˧˧ kɨw˧˦ kʰwaː˧˧ hawk˨˩ʔ/", "scientific research and discovery", "Đầu tư thỏa đáng cho nghiên cứu khoa học cơ bản là nền tảng phát triển bền vững. (Adequately investing in fundamental scientific research is the bedrock of sustainable development.)"),
    ("sở hữu trí tuệ", "/ʂəː˧˩˧ hɨw˧˩˧ ci˧˦ twe˨˩ʔ/", "intellectual property ownership", "Đăng ký bảo hộ nhãn hiệu và quyền sở hữu trí tuệ trên trường quốc tế. (Registering trademark protection and intellectual property ownership internationally.)"),
    ("trách nhiệm xã hội", "/caːk˧˦ ɲiəm˨˩ʔ saː˧˦ hoj˨˩ʔ/", "corporate social responsibility (CSR)", "Các tập đoàn lớn luôn chú trọng thực hiện trách nhiệm xã hội đối với cộng đồng. (Major corporations always emphasize implementing corporate social responsibility towards communities.)"),
    ("đạo đức nghề nghiệp", "/ɗaːw˨˩ʔ ɗɨk˧˦ ŋe˨˩ ŋiəp˨˩ʔ/", "professional work ethics", "Người làm công tác y tế và báo chí luôn phải đề cao đạo đức nghề nghiệp. (Healthcare workers and journalists must always uphold professional work ethics.)"),
    ("thượng tôn pháp luật", "/tʰɨəŋ˨˩ʔ ton˧˧ faːp˧˦ lwət˨˩ʔ/", "supremacy of the rule of law", "Xây dựng nhà nước pháp quyền đòi hỏi mọi công dân đều phải thượng tôn pháp luật. (Building a law-governed state requires all citizens to uphold the supremacy of the rule of law.)"),
    ("phòng chống tham nhũng", "/fawŋ˨˩ cəwŋ͡m˧˦ tʰaːm˧˧ ɲuŋ͡m˧˦/", "anti-corruption campaign", "Công tác phòng chống tham nhũng được tiến hành quyết liệt, không có vùng cấm. (Anti-corruption work is carried out resolutely without any forbidden zones.)"),
    ("minh bạch thông tin", "/mïŋ˧˧ ɓac˨˩ʔ tʰəwŋ͡m˧˧ tïn˧˧/", "transparency of public information", "Minh bạch thông tin trong các dự án đầu tư công giúp ngăn ngừa lãng phí thất thoát. (Information transparency in public investment projects prevents waste and leakage.)"),
    ("dân chủ cơ sở", "/zən˧˧ cu˧˩˧ kəː˧˧ ʂəː˧˩˧/", "grassroots democracy practice", "Thực hiện tốt quy chế dân chủ cơ sở theo phương châm dân biết, dân bàn, dân làm, dân kiểm tra. (Executing grassroots democracy well on the principle: people know, discuss, do, and inspect.)"),
    ("bản sắc dân tộc", "/ɓaːn˧˩˧ ʂak˧˦ zən˧˧ təwk˨˩ʔ/", "national cultural identity", "Hòa nhập mà không hòa tan, luôn kiên định giữ vững bản sắc dân tộc độc đáo. (Integrating without assimilating, steadfastly preserving the unique national cultural identity.)"),
    ("tự hào dân tộc", "/tɨ˨˩ʔ haːw˨˩ zən˧˧ təwk˨˩ʔ/", "national pride and patriotism", "Những chiến thắng thể thao vang dội khơi dậy mạnh mẽ niềm tự hào dân tộc trong nhân dân. (Resounding sporting triumphs strongly ignite the flame of national pride among the people.)"),
    ("tương thân tương ái", "/tɨəŋ˧˧ tʰən˧˧ tɨəŋ˧˧ ʔaːj˧˦/", "mutual affection and compassion", "Truyền thống tương thân tương ái là nguồn sức mạnh tinh thần vô giá của dân tộc ta. (The tradition of mutual affection and compassion is an invaluable spiritual strength of our nation.)"),
    ("chân thiện mỹ", "/cən˧˧ tʰiən˨˩ʔ mi˧˩˧/", "truth, goodness, and beauty values", "Văn học nghệ thuật có sứ mệnh cao cả là hướng con người tới những giá trị chân thiện mỹ. (Literature and art have the noble mission of guiding humans towards values of truth, goodness, and beauty.)")
]

EXPANSIONS_VI = [
    {"id": "F632A6B4", "name": "Từ Vựng Ôn Thi Năng Lực Tiếng Việt Sơ Cấp (Bậc 1-2)", "cards": VI_BEGINNER_NEW},
    {"id": "98A6F41F", "name": "Từ Vựng Ôn Thi Năng Lực Tiếng Việt Trung Cấp (Bậc 3-4)", "cards": VI_INTERMEDIATE_NEW}
]

def main():
    env = load_env()
    token, _, _ = login(env.get('PUBLISHER_EMAIL'), env.get('PUBLISHER_PASSWORD'), API_BASE)
    headers = {'Authorization': f'Bearer {token}', 'Content-Type': 'application/json'}
    registry = load_registry()

    for item in EXPANSIONS_VI:
        deck_id = item["id"]
        deck_name = item["name"]
        new_cards_raw = item["cards"]
        
        print(f"\n[*] Đang mở rộng deck tiếng Việt: '{deck_name}' ({deck_id})...")
        res = requests.get(f"{API_BASE}/vocab/public-decks/{deck_id}/flashcards")
        if res.status_code != 200:
            print(f"[!] Lỗi fetch cards: {res.status_code}")
            continue
            
        current_cards = res.json().get('data', [])
        existing_fronts = set(c.get('front', '').strip().lower() for c in current_cards)
        
        final_cards = list(current_cards)
        for front, phonetic, back, ex in new_cards_raw:
            if len(final_cards) >= 100:
                break
            if front.strip().lower() in existing_fronts:
                continue
            existing_fronts.add(front.strip().lower())
            final_cards.append({
                'front': front.strip(),
                'front_phonetic': phonetic.strip(),
                'back': back.strip(),
                'example': ex.strip(),
                'notes': '',
                'tags': [],
                'share_image': True
            })
            
        patch_res = requests.patch(f"{API_BASE}/vocab/public-decks/{deck_id}", json={'flashcards': final_cards}, headers=headers)
        if patch_res.status_code == 200:
            print(f"[+] Đã cập nhật deck {deck_id} lên EXACTLY {len(final_cards)} thẻ trên Backend!")
        else:
            print(f"[!] Lỗi PATCH deck {deck_id}: {patch_res.status_code}")
            continue
            
        all_fronts = [c.get('front', '').strip() for c in final_cards]
        for d in registry.get('decks', []):
            if d.get('id') == deck_id or d.get('name') == deck_name:
                d['card_count'] = len(final_cards)
                d['cards_sample'] = all_fronts
                break
                
        lang_idx = registry.get('vocabulary_index', {}).setdefault('vi', {})
        for w in all_fronts:
            if w not in lang_idx:
                lang_idx[w] = []
            if deck_name not in lang_idx[w]:
                lang_idx[w].append(deck_name)

    save_registry(registry)
    update_markdown_catalog(registry)
    print("\n[🎉 HOÀN TẤT MỞ RỘNG TOÀN BỘ 2 DECK TIẾNG VIỆT LÊN 100 THẺ]")

if __name__ == "__main__":
    main()
