#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
build_batch1_en_1_5.py
Generates 5 English-to-Vietnamese public vocabulary decks (Decks 1 to 5) for VocabFlip.
Validates exact card counts and zero duplicates with deck-registry.json or across the 5 decks.
"""

import json
import os
import sys

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
SKILL_ROOT = os.path.abspath(os.path.join(SCRIPT_DIR, ".."))
TMP_DIR = os.path.join(SKILL_ROOT, "tmp")
COVERS_DIR = os.path.join(TMP_DIR, "covers")
REGISTRY_PATH = os.path.join(SKILL_ROOT, "references", "deck-registry.json")


def make_card(front, phonetic, back, example_en, example_vi, tags):
    return {
        "front": front.strip(),
        "front_phonetic": phonetic.strip(),
        "back": back.strip(),
        "examples": [f"{example_en.strip()} ({example_vi.strip()})"],
        "tags": tags,
    }


# ==============================================================================
# DECK 1: TOEFL iBT (100 cards)
# ==============================================================================
DECK_01_CARDS = [
    # Subtopic 1: Đời sống học vụ & Giảng đường (25 cards)
    make_card(
        "syllabus", "/ˈsɪləbəs/",
        "(danh từ) đề cương môn học, chương trình giảng dạy chi tiết",
        "The professor distributed the course syllabus on the first day of class.",
        "Giáo sư đã phát đề cương môn học vào ngày học đầu tiên.",
        ["toefl", "campus"]
    ),
    make_card(
        "prerequisite", "/ˌpriːˈrekwəzɪt/",
        "(danh từ) môn học tiên quyết, điều kiện tiên quyết",
        "Introductory biology is a prerequisite for enrolling in advanced genetics.",
        "Sinh học đại cương là môn tiên quyết để đăng ký học di truyền học nâng cao.",
        ["toefl", "campus"]
    ),
    make_card(
        "dissertation", "/ˌdɪsərˈteɪʃn/",
        "(danh từ) luận án tiến sĩ, công trình nghiên cứu học thuật lớn",
        "She spent three years conducting fieldwork for her doctoral dissertation.",
        "Cô ấy đã dành ba năm đi thực địa cho luận án tiến sĩ của mình.",
        ["toefl", "campus"]
    ),
    make_card(
        "colloquium", "/kəˈloʊkwiəm/",
        "(danh từ) hội thảo chuyên đề học thuật, buổi tọa đàm khoa học",
        "Graduate students are required to present their findings at the spring colloquium.",
        "Nghiên cứu sinh được yêu cầu trình bày kết quả nghiên cứu tại hội thảo chuyên đề mùa xuân.",
        ["toefl", "campus"]
    ),
    make_card(
        "matriculate", "/məˈtrɪkjuleɪt/",
        "(động từ) chính thức nhập học, trúng tuyển vào đại học",
        "Over two thousand freshmen will matriculate at the university this autumn.",
        "Hơn hai nghìn tân sinh viên sẽ chính thức nhập học tại trường đại học vào mùa thu này.",
        ["toefl", "campus"]
    ),
    make_card(
        "stipend", "/ˈstaɪpend/",
        "(danh từ) khoản trợ cấp sinh hoạt phí định kỳ (cho nghiên cứu sinh/thực tập sinh)",
        "The fellowship includes full tuition coverage and a monthly living stipend.",
        "Học bổng nghiên cứu bao gồm toàn bộ học phí và khoản trợ cấp sinh hoạt hàng tháng.",
        ["toefl", "campus"]
    ),
    make_card(
        "sabbatical", "/səˈbætɪkl/",
        "(danh từ) kỳ nghỉ phép nghiên cứu (dành cho giảng viên đại học)",
        "Professor Miller is on sabbatical this semester to write a textbook in Rome.",
        "Giáo sư Miller đang trong kỳ nghỉ phép nghiên cứu học kỳ này để viết giáo trình tại Rome.",
        ["toefl", "campus"]
    ),
    make_card(
        "plagiarism", "/ˈpleɪdʒərɪzəm/",
        "(danh từ) hành vi đạo văn, sao chép ý tưởng học thuật",
        "The university enforces strict penalties against any form of academic plagiarism.",
        "Trường đại học áp dụng các hình phạt nghiêm khắc đối với mọi hình thức đạo văn học thuật.",
        ["toefl", "campus"]
    ),
    make_card(
        "curriculum", "/kəˈrɪkjələm/",
        "(danh từ) chương trình đào tạo tổng thể của khóa học hoặc nhà trường",
        "The engineering department revised its undergraduate curriculum to include data science.",
        "Khoa kỹ thuật đã sửa đổi chương trình đào tạo đại học để đưa khoa học dữ liệu vào giảng dạy.",
        ["toefl", "campus"]
    ),
    make_card(
        "elective", "/ɪˈlektɪv/",
        "(danh từ/tính từ) môn học tự chọn; thuộc về tự chọn",
        "Students may choose two fine arts electives to fulfill their graduation requirements.",
        "Sinh viên có thể chọn hai môn tự chọn nghệ thuật để hoàn thành điều kiện tốt nghiệp.",
        ["toefl", "campus"]
    ),
    make_card(
        "registrar", "/ˈredʒɪstrɑːr/",
        "(danh từ) phòng đào tạo, cán bộ quản lý hồ sơ học vụ",
        "You must submit your official transcript request to the university registrar.",
        "Bạn phải nộp yêu cầu cấp bảng điểm chính thức cho phòng đào tạo của trường.",
        ["toefl", "campus"]
    ),
    make_card(
        "dormitory", "/ˈdɔːrmətɔːri/",
        "(danh từ) ký túc xá sinh viên",
        "First-year students are encouraged to live in an on-campus dormitory.",
        "Sinh viên năm nhất được khuyến khích ở tại ký túc xá trong khuôn viên trường.",
        ["toefl", "campus"]
    ),
    make_card(
        "fraternity", "/frəˈtɜːrnəti/",
        "(danh từ) hội nam sinh viên đại học, hội huynh đệ",
        "The fraternity organized a charity book drive on the main campus quad.",
        "Hội nam sinh viên đã tổ chức đợt quyên góp sách từ thiện tại sân chính của trường.",
        ["toefl", "campus"]
    ),
    make_card(
        "sorority", "/səˈrɔːrəti/",
        "(danh từ) hội nữ sinh viên đại học",
        "Joining a sorority helped her build a strong network of peers at college.",
        "Tham gia hội nữ sinh giúp cô ấy xây dựng mạng lưới bạn bè vững chắc ở trường đại học.",
        ["toefl", "campus"]
    ),
    make_card(
        "tuition", "/tuˈɪʃn/",
        "(danh từ) học phí đại học",
        "Out-of-state students generally pay higher tuition than local residents.",
        "Sinh viên ngoại tỉnh thường đóng mức học phí cao hơn cư dân địa phương.",
        ["toefl", "campus"]
    ),
    make_card(
        "commencement", "/kəˈmensmənt/",
        "(danh từ) lễ tốt nghiệp, lễ trao bằng đại học",
        "A renowned historian delivered the keynote address at the spring commencement.",
        "Một sử gia danh tiếng đã có bài diễn văn chính tại lễ tốt nghiệp mùa xuân.",
        ["toefl", "campus"]
    ),
    make_card(
        "dean", "/diːn/",
        "(danh từ) trưởng khoa, chủ nhiệm khoa tại trường đại học",
        "You need written permission from the dean to overload your course credits.",
        "Bạn cần giấy phép bằng văn bản từ trưởng khoa để đăng ký vượt số tín chỉ quy định.",
        ["toefl", "campus"]
    ),
    make_card(
        "faculty", "/ˈfæklti/",
        "(danh từ) đội ngũ giảng viên của trường hoặc khoa",
        "The faculty voted to extend library hours during the final examination period.",
        "Đội ngũ giảng viên đã bỏ phiếu kéo dài giờ mở cửa thư viện trong kỳ thi cuối kỳ.",
        ["toefl", "campus"]
    ),
    make_card(
        "tenure", "/ˈtenjər/",
        "(danh từ) biên chế giảng dạy chính thức suốt đời tại đại học",
        "After publishing two influential monographs, Dr. Chen was granted academic tenure.",
        "Sau khi xuất bản hai chuyên khảo có tầm ảnh hưởng, Tiến sĩ Chen đã được cấp biên chế chính thức.",
        ["toefl", "campus"]
    ),
    make_card(
        "symposium", "/sɪmˈpoʊziəm/",
        "(danh từ) hội nghị chuyên đề học thuật",
        "Scholars from twelve countries gathered for the annual linguistics symposium.",
        "Các học giả từ mười hai quốc gia đã tụ họp cho hội nghị chuyên đề ngôn ngữ học thường niên.",
        ["toefl", "campus"]
    ),
    make_card(
        "pedagogy", "/ˈpedəɡɑːdʒi/",
        "(danh từ) phương pháp sư phạm, khoa học giáo dục",
        "Modern pedagogy emphasizes active student inquiry over rote memorization.",
        "Phương pháp sư phạm hiện đại nhấn mạnh sự tìm tòi chủ động của người học hơn là học vẹt.",
        ["toefl", "campus"]
    ),
    make_card(
        "matriculation", "/məˌtrɪkjuˈleɪʃn/",
        "(danh từ) sự đăng ký nhập học đại học, lễ nhập học",
        "Proof of immunization is mandatory prior to university matriculation.",
        "Giấy chứng nhận tiêm chủng là bắt buộc trước khi làm thủ tục nhập học đại học.",
        ["toefl", "campus"]
    ),
    make_card(
        "undergraduate", "/ˌʌndərˈɡrædʒuət/",
        "(danh từ/tính từ) sinh viên đại học (chưa tốt nghiệp); thuộc bậc đại học",
        "Several undergraduate assistants helped catalog the ancient pottery shards.",
        "Một số trợ lý là sinh viên đại học đã giúp phân loại các mảnh gốm cổ.",
        ["toefl", "campus"]
    ),
    make_card(
        "convocation", "/ˌkɑːnvəˈkeɪʃn/",
        "(danh từ) lễ khai giảng trọng thể hoặc hội nghị toàn trường",
        "All incoming students gathered in the auditorium for the autumn convocation.",
        "Tất cả tân sinh viên đã tập trung tại hội trường cho lễ khai giảng mùa thu.",
        ["toefl", "campus"]
    ),
    make_card(
        "valedictorian", "/ˌvælɪdɪkˈtɔːriən/",
        "(danh từ) thủ khoa đầu ra đại diện phát biểu tại lễ tốt nghiệp",
        "As class valedictorian, she reflected on four years of shared academic growth.",
        "Với tư cách là thủ khoa tốt nghiệp, cô ấy đã nhìn lại bốn năm cùng nhau trưởng thành trong học tập.",
        ["toefl", "campus"]
    ),

    # Subtopic 2: Khảo cổ học & Lịch sử cổ đại (25 cards)
    make_card(
        "excavation", "/ˌekskəˈveɪʃn/",
        "(danh từ) sự khai quật khảo cổ; khu vực khai quật",
        "Systematic excavation at the river valley revealed a Bronze Age settlement.",
        "Cuộc khai quật có hệ thống tại thung lũng sông đã hé lộ một khu định cư thời kỳ Đồ Đồng.",
        ["toefl", "archaeology"]
    ),
    make_card(
        "artifact", "/ˈɑːrtɪfækt/",
        "(danh từ) hiện vật, cổ vật do con người chế tác",
        "Each stone artifact was carefully photographed before being removed from the trench.",
        "Mỗi hiện vật bằng đá đều được chụp ảnh cẩn thận trước khi đưa lên khỏi hào khai quật.",
        ["toefl", "archaeology"]
    ),
    make_card(
        "antiquity", "/ænˈtɪkwəti/",
        "(danh từ) thời cổ đại; tính chất cổ xưa",
        "Trade routes across the Mediterranean flourished throughout classical antiquity.",
        "Các tuyến đường thương mại khắp Địa Trung Hải đã phát triển rực rỡ suốt thời kỳ cổ đại Hy-La.",
        ["toefl", "archaeology"]
    ),
    make_card(
        "chronology", "/krəˈnɑːlədʒi/",
        "(danh từ) niên biểu, trình tự thời gian lịch sử",
        "Tree-ring dating helped archaeologists establish an accurate chronology for the site.",
        "Phương pháp định tuổi qua vòng gỗ đã giúp các nhà khảo cổ thiết lập niên biểu chính xác cho di chỉ.",
        ["toefl", "archaeology"]
    ),
    make_card(
        "sedentary", "/ˈsednteri/",
        "(tính từ) định cư một chỗ (ngược với du mục); ít vận động",
        "The transition from foraging to agriculture enabled a sedentary lifestyle.",
        "Sự chuyển đổi từ săn bắt hái lượm sang nông nghiệp đã tạo điều kiện cho lối sống định cư.",
        ["toefl", "archaeology"]
    ),
    make_card(
        "nomadic", "/noʊˈmædɪk/",
        "(tính từ) du mục, nay đây mai đó",
        "Nomadic herders migrated seasonally across the steppes in search of pasture.",
        "Những người chăn nuôi du mục di cư theo mùa khắp thảo nguyên để tìm đồng cỏ.",
        ["toefl", "archaeology"]
    ),
    make_card(
        "agrarian", "/əˈɡreriən/",
        "(tính từ) thuộc về nông nghiệp, dựa vào canh tác ruộng đất",
        "Early river civilizations developed complex irrigation to support agrarian economies.",
        "Các nền văn minh lưu vực sông sơ khai đã phát triển hệ thống thủy lợi phức tạp để phục vụ kinh tế nông nghiệp.",
        ["toefl", "archaeology"]
    ),
    make_card(
        "inscription", "/ɪnˈskrɪpʃn/",
        "(danh từ) văn bia, dòng chữ khắc trên đá hoặc kim loại",
        "Linguists deciphered the royal inscription carved into the limestone monument.",
        "Các nhà ngôn ngữ học đã giải mã dòng chữ khắc hoàng gia trên đài tưởng niệm đá vôi.",
        ["toefl", "archaeology"]
    ),
    make_card(
        "hieroglyphics", "/ˌhaɪərəˈɡlɪfɪks/",
        "(danh từ) chữ tượng hình (đặc biệt của Ai Cập cổ đại)",
        "The temple walls were covered in intricate hieroglyphics depicting pharaonic rituals.",
        "Những bức tường đền thờ phủ đầy chữ tượng hình tinh xảo miêu tả nghi lễ của các pharaoh.",
        ["toefl", "archaeology"]
    ),
    make_card(
        "radiocarbon", "/ˌreɪdioʊˈkɑːrbən/",
        "(danh từ) đồng vị cacbon phóng xạ (dùng để định niên đại cổ vật hữu cơ)",
        "Radiocarbon analysis confirmed that the woven basket was over five thousand years old.",
        "Phân tích cacbon phóng xạ xác nhận chiếc giỏ đan đã hơn năm nghìn năm tuổi.",
        ["toefl", "archaeology"]
    ),
    make_card(
        "monolith", "/ˈmɑːnəlɪθ/",
        "(danh từ) khối đá nguyên khối khổng lồ (dùng làm cột hoặc tượng cổ)",
        "How prehistoric builders transported the twenty-ton monolith remains a subject of debate.",
        "Cách những người thợ tiền sử vận chuyển khối đá nguyên khối nặng hai mươi tấn vẫn là chủ đề tranh luận.",
        ["toefl", "archaeology"]
    ),
    make_card(
        "paleolithic", "/ˌpeɪliəˈlɪθɪk/",
        "(tính từ) thuộc Thời đại Đồ đá cũ",
        "Paleolithic cave paintings in Europe often portray wild horses and bison.",
        "Tranh vẽ hang động thời Đồ đá cũ ở châu Âu thường khắc họa ngựa hoang và bò rừng.",
        ["toefl", "archaeology"]
    ),
    make_card(
        "neolithic", "/ˌniːəˈlɪθɪk/",
        "(tính từ) thuộc Thời đại Đồ đá mới",
        "Polished stone axes and pottery vessels are hallmarks of Neolithic settlements.",
        "Rìu đá mài nhẵn và đồ gốm là những dấu ấn đặc trưng của các khu định cư thời Đồ đá mới.",
        ["toefl", "archaeology"]
    ),
    make_card(
        "domestication", "/dəˌmestɪˈkeɪʃn/",
        "(danh từ) sự thuần hóa (động vật hoang dã hoặc cây trồng)",
        "The domestication of wheat and barley transformed human diets in the Fertile Crescent.",
        "Việc thuần hóa lúa mì và lúa mạch đã làm thay đổi chế độ ăn của loài người tại vùng Lưỡi liềm Màu mỡ.",
        ["toefl", "archaeology"]
    ),
    make_card(
        "metallurgy", "/ˈmetlɜːrdʒi/",
        "(danh từ) kỹ thuật luyện kim",
        "Advances in copper and tin metallurgy ushered in a new era of toolmaking.",
        "Những tiến bộ trong kỹ thuật luyện đồng và thiếc đã mở ra kỷ nguyên chế tạo công cụ mới.",
        ["toefl", "archaeology"]
    ),
    make_card(
        "epoch", "/ˈepək/",
        "(danh từ) kỷ nguyên, thời đại lịch sử hoặc địa chất quan trọng",
        "The invention of the printing press marked a pivotal epoch in European history.",
        "Phát minh ra máy in đã đánh dấu một kỷ nguyên bước ngoặt trong lịch sử châu Âu.",
        ["toefl", "archaeology"]
    ),
    make_card(
        "relic", "/ˈrelɪk/",
        "(danh từ) di vật, tàn tích còn sót lại từ thời xưa",
        "The rusted sword was preserved as a precious relic of the medieval siege.",
        "Thanh kiếm gỉ sét được bảo tồn như một di vật quý giá của cuộc vây hãm thời Trung cổ.",
        ["toefl", "archaeology"]
    ),
    make_card(
        "citadel", "/ˈsɪtədel/",
        "(danh từ) thành lũy, pháo đài trung tâm bảo vệ thành phố cổ",
        "Residents retreated inside the fortified hilltop citadel whenever invaders approached.",
        "Cư dân rút vào bên trong thành lũy kiên cố trên đồi mỗi khi quân xâm lược tiến đến.",
        ["toefl", "archaeology"]
    ),
    make_card(
        "parchment", "/ˈpɑːrtʃmənt/",
        "(danh từ) giấy da cừu/dê dùng để viết bản thảo thời cổ và trung đại",
        "Monks painstakingly copied classical manuscripts onto durable sheets of parchment.",
        "Các tu sĩ đã tỉ mỉ chép lại các bản thảo cổ điển lên những tờ giấy da bền bỉ.",
        ["toefl", "archaeology"]
    ),
    make_card(
        "imperialism", "/ɪmˈpɪriəlɪzəm/",
        "(danh từ) chủ nghĩa đế quốc, sự bành trướng lãnh thổ",
        "The lecture examined how Roman imperialism reshaped trade networks across Europe.",
        "Bài giảng phân tích cách sự bành trướng đế quốc La Mã tái định hình mạng lưới thương mại khắp châu Âu.",
        ["toefl", "archaeology"]
    ),
    make_card(
        "feudalism", "/ˈfjuːdəlɪzəm/",
        "(danh từ) chế độ phong kiến",
        "Under medieval feudalism, vassals pledged military service in exchange for land.",
        "Dưới chế độ phong kiến thời Trung cổ, chư hầu thề phục vụ quân sự để đổi lấy đất đai.",
        ["toefl", "archaeology"]
    ),
    make_card(
        "vassal", "/ˈvæsl/",
        "(danh từ) chư hầu, bề tôi nhận đất từ lãnh chúa phong kiến",
        "A loyal vassal was obligated to pay tribute and defend the lord's territory.",
        "Một chư hầu trung thành có nghĩa vụ triều cống và bảo vệ lãnh thổ của lãnh chúa.",
        ["toefl", "archaeology"]
    ),
    make_card(
        "dynastic", "/daɪˈnæstɪk/",
        "(tính từ) thuộc về triều đại, vương triều",
        "Internal rebellions and severe drought contributed to the collapse of dynastic rule.",
        "Các cuộc nổi loạn nội bộ và hạn hán khốc liệt đã góp phần làm sụp đổ sự cai trị của vương triều.",
        ["toefl", "archaeology"]
    ),
    make_card(
        "sarcophagus", "/sɑːrˈkɑːfəɡəs/",
        "(danh từ) quan tài bằng đá được chạm khắc tinh xảo thời cổ đại",
        "Archaeologists uncovered an intact marble sarcophagus inside the subterranean tomb.",
        "Các nhà khảo cổ đã phát hiện một quan tài đá cẩm thạch nguyên vẹn bên trong ngôi mộ ngầm.",
        ["toefl", "archaeology"]
    ),
    make_card(
        "cuneiform", "/ˈkjuːniɪfɔːrm/",
        "(danh từ/tính từ) chữ hình nêm của vùng Lưỡng Hà cổ đại",
        "Clay tablets inscribed with cuneiform records provide insight into Babylonian commerce.",
        "Những phiến đất sét khắc chữ hình nêm mang lại cái nhìn sâu sắc về thương mại Babylon.",
        ["toefl", "archaeology"]
    ),

    # Subtopic 3: Tâm lý học & Hành vi con người (25 cards)
    make_card(
        "cognition", "/kɑːɡˈnɪʃn/",
        "(danh từ) nhận thức, quá trình tư duy và tiếp thu tri thức",
        "Sleep deprivation significantly impairs human memory and higher-level cognition.",
        "Tình trạng thiếu ngủ làm suy giảm đáng kể trí nhớ và khả năng nhận thức bậc cao của con người.",
        ["toefl", "psychology"]
    ),
    make_card(
        "stimulus", "/ˈstɪmjələs/",
        "(danh từ) tác nhân kích thích (số nhiều: stimuli)",
        "The pupils constrict automatically in response to a bright visual stimulus.",
        "Đồng tử tự động co lại để phản ứng với tác nhân kích thích thị giác chói sáng.",
        ["toefl", "psychology"]
    ),
    make_card(
        "conditioning", "/kənˈdɪʃənɪŋ/",
        "(danh từ) sự phản xạ có điều kiện, quá trình điều kiện hóa hành vi",
        "Pavlov demonstrated classical conditioning by pairing a bell sound with food.",
        "Pavlov đã chứng minh phản xạ có điều kiện cổ điển bằng cách kết hợp tiếng chuông với thức ăn.",
        ["toefl", "psychology"]
    ),
    make_card(
        "heuristic", "/hjuˈrɪstɪk/",
        "(danh từ/tính từ) lối tắt tư duy dựa trên kinh nghiệm; tự nghiệm",
        "Consumers often rely on a mental heuristic when making rapid purchasing decisions.",
        "Người tiêu dùng thường dựa vào lối tắt tư duy khi đưa ra quyết định mua hàng nhanh chóng.",
        ["toefl", "psychology"]
    ),
    make_card(
        "dissonance", "/ˈdɪsənəns/",
        "(danh từ) sự bất hòa nhận thức, sự xung đột tâm lý hoặc âm thanh",
        "Cognitive dissonance occurs when a person's actions contradict their core beliefs.",
        "Sự bất hòa nhận thức xảy ra khi hành động của một người mâu thuẫn với niềm tin cốt lõi của họ.",
        ["toefl", "psychology"]
    ),
    make_card(
        "altruism", "/ˈæltruɪzəm/",
        "(danh từ) lòng vị tha, hành vi hy sinh vì lợi ích của người khác",
        "Evolutionary biologists have long debated the origins of altruism in social insects.",
        "Các nhà sinh học tiến hóa từ lâu đã tranh luận về nguồn gốc của tập tính vị tha ở côn trùng xã hội.",
        ["toefl", "psychology"]
    ),
    make_card(
        "conformity", "/kənˈfɔːrməti/",
        "(danh từ) sự tuân theo đám đông, tính khuôn phép theo chuẩn mực nhóm",
        "Asch's famous line experiments illustrated the powerful pressure of social conformity.",
        "Các thí nghiệm đoạn thẳng nổi tiếng của Asch đã minh họa áp lực mạnh mẽ của sự tuân theo đám đông.",
        ["toefl", "psychology"]
    ),
    make_card(
        "introspection", "/ˌɪntrəˈspekʃn/",
        "(danh từ) sự tự quan sát nội tâm, sự tự chiêm nghiệm",
        "Early psychologists used structured introspection to examine conscious thought processes.",
        "Các nhà tâm lý học thời kỳ đầu đã dùng phương pháp tự quan sát nội tâm có cấu trúc để nghiên cứu tư duy có ý thức.",
        ["toefl", "psychology"]
    ),
    make_card(
        "temperament", "/ˈtemprəmənt/",
        "(danh từ) khí chất bẩm sinh, tính khí",
        "Twin studies suggest that infant temperament has a strong hereditary component.",
        "Các nghiên cứu về trẻ sinh đôi cho thấy khí chất ở trẻ sơ sinh có yếu tố di truyền mạnh mẽ.",
        ["toefl", "psychology"]
    ),
    make_card(
        "egocentric", "/ˌiːɡoʊˈsentrɪk/",
        "(tính từ) lấy bản thân làm trung tâm (đặc điểm tư duy trẻ nhỏ theo Piaget)",
        "According to Piaget, toddlers in the preoperational stage exhibit egocentric thinking.",
        "Theo Piaget, trẻ nhỏ ở giai đoạn tiền thao tác thể hiện lối tư duy lấy bản thân làm trung tâm.",
        ["toefl", "psychology"]
    ),
    make_card(
        "reinforcement", "/ˌriːɪnˈfɔːrsmənt/",
        "(danh từ) sự củng cố hành vi (bằng phần thưởng hoặc hệ quả)",
        "Positive reinforcement is generally more effective than punishment in shaping behavior.",
        "Sự củng cố tích cực thường hiệu quả hơn hình phạt trong việc định hình hành vi.",
        ["toefl", "psychology"]
    ),
    make_card(
        "habituation", "/həˌbɪtʃuˈeɪʃn/",
        "(danh từ) sự quen nhờn (giảm phản ứng sau khi tiếp xúc lặp lại với kích thích)",
        "Through habituation, city dwellers eventually stop noticing the sound of passing trains.",
        "Nhờ hiện tượng quen nhờn, cư dân thành phố dần không còn để ý đến tiếng tàu chạy qua.",
        ["toefl", "psychology"]
    ),
    make_card(
        "inhibitory", "/ɪnˈhɪbətɔːri/",
        "(tính từ) có tác dụng ức chế, kìm hãm (xung thần kinh hoặc hành vi)",
        "The prefrontal cortex plays a vital role in inhibitory control and impulse regulation.",
        "Vỏ não trước trán đóng vai trò thiết yếu trong việc kiểm soát ức chế và điều chỉnh sự bốc đồng.",
        ["toefl", "psychology"]
    ),
    make_card(
        "bystander", "/ˈbaɪstændər/",
        "(danh từ) người đứng ngoài chứng kiến sự việc",
        "The bystander effect explains why individuals are less likely to help in a large crowd.",
        "Hiệu ứng người ngoài cuộc giải thích tại sao các cá nhân ít có xu hướng giúp đỡ hơn khi ở trong đám đông lớn.",
        ["toefl", "psychology"]
    ),
    make_card(
        "extrinsic", "/ɪkˈstrɪnzɪk/",
        "(tính từ) ngoại tại, đến từ bên ngoài (như phần thưởng vật chất)",
        "Relying solely on extrinsic rewards can sometimes undermine a child's love of learning.",
        "Việc chỉ dựa vào phần thưởng ngoại tại đôi khi có thể làm giảm niềm yêu thích học tập của trẻ.",
        ["toefl", "psychology"]
    ),
    make_card(
        "intrinsic", "/ɪnˈtrɪnzɪk/",
        "(tính từ) nội tại, xuất phát từ bản chất bên trong",
        "Students with strong intrinsic motivation pursue challenging topics out of pure curiosity.",
        "Những sinh viên có động lực nội tại mạnh mẽ theo đuổi các chủ đề khó vì sự tò mò thuần túy.",
        ["toefl", "psychology"]
    ),
    make_card(
        "perception", "/pərˈsepʃn/",
        "(danh từ) tri giác, sự cảm nhận và giải mã thông tin giác quan",
        "Optical illusions reveal how the brain actively constructs visual perception.",
        "Ảo giác quang học cho thấy bộ não chủ động kiến tạo tri giác thị giác như thế nào.",
        ["toefl", "psychology"]
    ),
    make_card(
        "subconscious", "/ˌsʌbˈkɑːnʃəs/",
        "(tính từ/danh từ) thuộc về tiềm thức; tầng tiềm thức",
        "Subconscious biases can subtly influence how interviewers evaluate job candidates.",
        "Những định kiến trong tiềm thức có thể âm thầm ảnh hưởng đến cách người phỏng vấn đánh giá ứng viên.",
        ["toefl", "psychology"]
    ),
    make_card(
        "neuroplasticity", "/ˌnʊroʊplæˈstɪsəti/",
        "(danh từ) tính khả biến thần kinh (khả năng tự tái cấu trúc của não bộ)",
        "Learning a musical instrument demonstrates the remarkable neuroplasticity of the human brain.",
        "Việc học một nhạc cụ minh chứng cho tính khả biến thần kinh đáng kinh ngạc của bộ não con người.",
        ["toefl", "psychology"]
    ),
    make_card(
        "amnesia", "/æmˈniːʒə/",
        "(danh từ) chứng mất trí nhớ",
        "Damage to the hippocampus can result in severe anterograde amnesia.",
        "Tổn thương vùng hồi hải mã có thể dẫn đến chứng mất trí nhớ thuận chiều nghiêm trọng.",
        ["toefl", "psychology"]
    ),
    make_card(
        "empathy", "/ˈempəθi/",
        "(danh từ) sự thấu cảm, khả năng đặt mình vào cảm xúc của người khác",
        "Mirror neurons are believed to play a foundational role in human empathy.",
        "Các tế bào thần kinh phản chiếu được cho là đóng vai trò nền tảng trong sự thấu cảm của con người.",
        ["toefl", "psychology"]
    ),
    make_card(
        "aversion", "/əˈvɜːrʒn/",
        "(danh từ) sự ác cảm, tâm lý ghê sợ hoặc né tránh mạnh mẽ",
        "Animals quickly develop a taste aversion to foods associated with nausea.",
        "Động vật nhanh chóng hình thành sự né tránh mùi vị đối với những thức ăn gắn liền với cảm giác buồn nôn.",
        ["toefl", "psychology"]
    ),
    make_card(
        "schema", "/ˈskiːmə/",
        "(danh từ) sơ đồ nhận thức, khung khái niệm trong tâm trí",
        "Children constantly update their mental schema as they encounter unfamiliar objects.",
        "Trẻ em liên tục cập nhật sơ đồ nhận thức trong tâm trí khi tiếp xúc với những vật thể lạ.",
        ["toefl", "psychology"]
    ),
    make_card(
        "metacognition", "/ˌmetəkɑːɡˈnɪʃn/",
        "(danh từ) siêu nhận thức (khả năng tự nhận biết và điều chỉnh quá trình tư duy của chính mình)",
        "Effective study strategies depend heavily on a student's level of metacognition.",
        "Các chiến lược học tập hiệu quả phụ thuộc rất lớn vào mức độ siêu nhận thức của học sinh.",
        ["toefl", "psychology"]
    ),
    make_card(
        "catharsis", "/kəˈθɑːrsɪs/",
        "(danh từ) sự giải tỏa cảm xúc bị dồn nén (qua nghệ thuật hoặc tâm lý)",
        "Aristotle argued that watching tragic drama provides audiences with emotional catharsis.",
        "Aristotle lập luận rằng việc xem bi kịch mang lại cho khán giả sự thanh lọc và giải tỏa cảm xúc.",
        ["toefl", "psychology"]
    ),

    # Subtopic 4: Nghệ thuật, Văn học & Nhân chủng học (25 cards)
    make_card(
        "ethnography", "/eθˈnɑːɡrəfi/",
        "(danh từ) dân tộc chí; phương pháp nghiên cứu điền dã văn hóa tộc người",
        "Writing a detailed ethnography requires living among the community for many months.",
        "Việc viết một công trình dân tộc chí chi tiết đòi hỏi phải sống cùng cộng đồng đó trong nhiều tháng.",
        ["toefl", "social-science"]
    ),
    make_card(
        "folklore", "/ˈfoʊklɔːr/",
        "(danh từ) văn hóa dân gian, truyền thuyết và tín ngưỡng truyền miệng",
        "Local folklore preserves ancient cautionary tales passed down through generations.",
        "Văn hóa dân gian địa phương lưu giữ những câu chuyện răn dạy cổ xưa truyền qua nhiều thế hệ.",
        ["toefl", "social-science"]
    ),
    make_card(
        "kinship", "/ˈkɪnʃɪp/",
        "(danh từ) quan hệ huyết thống, hệ thống thân tộc trong nhân chủng học",
        "Anthropologists study kinship systems to understand how tribal societies organize property.",
        "Các nhà nhân chủng học nghiên cứu hệ thống thân tộc để hiểu cách các xã hội bộ lạc tổ chức tài sản.",
        ["toefl", "social-science"]
    ),
    make_card(
        "matriarchal", "/ˌmeɪtriˈɑːrkl/",
        "(tính từ) theo chế độ mẫu hệ, do phụ nữ đứng đầu",
        "In a matriarchal society, lineage and inheritance are traced through the mother's line.",
        "Trong một xã hội mẫu hệ, dòng dõi và quyền thừa kế được tính theo phía người mẹ.",
        ["toefl", "social-science"]
    ),
    make_card(
        "patriarchal", "/ˌpeɪtriˈɑːrkl/",
        "(tính từ) theo chế độ phụ hệ, gia trưởng",
        "Traditional patriarchal structures placed political authority in the hands of male elders.",
        "Các cấu trúc phụ hệ truyền thống đặt quyền lực chính trị vào tay những bậc trưởng lão nam giới.",
        ["toefl", "social-science"]
    ),
    make_card(
        "egalitarian", "/ɪˌɡælɪˈteriən/",
        "(tính từ) bình đẳng, đề cao sự ngang hàng về quyền lợi xã hội",
        "Foraging bands were typically egalitarian, sharing food resources equally among members.",
        "Các nhóm săn bắt hái lượm thường mang tính bình đẳng, chia sẻ nguồn thức ăn đều cho các thành viên.",
        ["toefl", "social-science"]
    ),
    make_card(
        "assimilation", "/əˌsɪməˈleɪʃn/",
        "(danh từ) sự đồng hóa văn hóa; sự tiếp thu tri thức",
        "Immigrant communities often balance cultural assimilation with the preservation of heritage.",
        "Các cộng đồng nhập cư thường cân bằng giữa sự hội nhập văn hóa và việc gìn giữ di sản cội nguồn.",
        ["toefl", "social-science"]
    ),
    make_card(
        "vernacular", "/vərˈnækjələr/",
        "(danh từ/tính từ) ngôn ngữ bản địa đời thường; kiến trúc dân gian bản địa",
        "Dante chose to write his epic poem in the Italian vernacular rather than Latin.",
        "Dante đã chọn viết thiên sử thi của mình bằng tiếng Ý bản địa thay vì tiếng Latinh.",
        ["toefl", "social-science"]
    ),
    make_card(
        "avant-garde", "/ˌævɑːŋˈɡɑːrd/",
        "(danh từ/tính từ) trào lưu tiên phong, phá cách trong nghệ thuật",
        "The avant-garde painters rejected traditional perspective in favor of geometric abstraction.",
        "Các họa sĩ thuộc trào lưu tiên phong đã bác bỏ luật phối cảnh truyền thống để hướng tới trừu tượng hình học.",
        ["toefl", "social-science"]
    ),
    make_card(
        "renaissance", "/ˈrenəsɑːns/",
        "(danh từ) thời kỳ Phục hưng; sự hồi sinh mạnh mẽ của văn hóa nghệ thuật",
        "The Harlem Renaissance sparked an unprecedented flourishing of African American literature and jazz.",
        "Thời kỳ Phục hưng Harlem đã khơi nguồn cho sự nở rộ chưa từng có của văn học và nhạc jazz người Mỹ gốc Phi.",
        ["toefl", "social-science"]
    ),
    make_card(
        "fresco", "/ˈfreskoʊ/",
        "(danh từ) bức bích họa (vẽ màu nước trên lớp vữa tường còn ướt)",
        "Moisture seeping through the plaster threatened to damage the sixteenth-century fresco.",
        "Độ ẩm thấm qua lớp vữa có nguy cơ làm hỏng bức bích họa từ thế kỷ mười sáu.",
        ["toefl", "social-science"]
    ),
    make_card(
        "mosaic", "/moʊˈzeɪɪk/",
        "(danh từ) nghệ thuật khảm (ghép từ các mảnh đá, gốm hoặc thủy tinh màu)",
        "Byzantine artisans decorated cathedral domes with shimmering gold-leaf mosaic tiles.",
        "Các nghệ nhân Byzantine đã trang trí mái vòm nhà thờ bằng những viên gạch khảm dát vàng lấp lánh.",
        ["toefl", "social-science"]
    ),
    make_card(
        "chiaroscuro", "/kiˌɑːrəˈskʊroʊ/",
        "(danh từ) kỹ thuật tương phản sáng tối mạnh trong hội họa",
        "Rembrandt mastered chiaroscuro to create dramatic depth and emotional intensity in portraits.",
        "Rembrandt đã làm chủ kỹ thuật tương phản sáng tối để tạo chiều sâu kịch tính và cảm xúc mãnh liệt cho tranh chân dung.",
        ["toefl", "social-science"]
    ),
    make_card(
        "allegory", "/ˈæləɡɔːri/",
        "(danh từ) truyện ngụ ngôn ẩn dụ, tác phẩm nghệ thuật mang ý nghĩa biểu trưng",
        "The novel functions as a political allegory critiquing authoritarian regimes.",
        "Cuốn tiểu thuyết đóng vai trò như một tác phẩm ẩn dụ chính trị phê phán các chế độ độc đoán.",
        ["toefl", "social-science"]
    ),
    make_card(
        "satire", "/ˈsætaɪər/",
        "(danh từ) thể loại châm biếm, trào phúng trong văn học nghệ thuật",
        "Jonathan Swift used biting satire to expose the social injustices of his era.",
        "Jonathan Swift đã sử dụng nghệ thuật châm biếm sắc sảo để phơi bày những bất công xã hội thời đại ông.",
        ["toefl", "social-science"]
    ),
    make_card(
        "protagonist", "/proʊˈtæɡənɪst/",
        "(danh từ) nhân vật chính trong tác phẩm văn học, kịch hoặc điện ảnh",
        "Throughout the play, the protagonist struggles between personal ambition and moral duty.",
        "Xuyên suốt vở kịch, nhân vật chính giằng xé giữa tham vọng cá nhân và bổn phận đạo đức.",
        ["toefl", "social-science"]
    ),
    make_card(
        "motif", "/moʊˈtiːf/",
        "(danh từ) mô-típ, hình tượng hoặc chủ đề lặp đi lặp lại trong tác phẩm nghệ thuật",
        "The recurring motif of water symbolizes renewal and transformation in her poetry.",
        "Mô-típ nước lặp đi lặp lại tượng trưng cho sự tái sinh và chuyển hóa trong thơ của bà.",
        ["toefl", "social-science"]
    ),
    make_card(
        "aesthetic", "/esˈθetɪk/",
        "(tính từ/danh từ) thuộc về thẩm mỹ; quan điểm mỹ học",
        "Minimalist architecture prioritizes clean geometric lines and functional aesthetic appeal.",
        "Kiến trúc tối giản ưu tiên những đường nét hình học thanh thoát và vẻ đẹp thẩm mỹ giàu công năng.",
        ["toefl", "social-science"]
    ),
    make_card(
        "iconography", "/ˌaɪkəˈnɑːɡrəfi/",
        "(danh từ) hệ thống biểu tượng hình ảnh trong hội họa hoặc tôn giáo",
        "Art historians analyze medieval iconography to decode the hidden meanings of altar paintings.",
        "Các nhà sử học nghệ thuật phân tích hệ thống biểu tượng thời Trung cổ để giải mã ý nghĩa ẩn giấu của tranh thờ.",
        ["toefl", "social-science"]
    ),
    make_card(
        "patronage", "/ˈpeɪtrənɪdʒ/",
        "(danh từ) sự bảo trợ nghệ thuật (của giới quý tộc, hoàng gia hoặc thương nhân)",
        "Wealthy merchant families in Florence provided generous patronage to Renaissance sculptors.",
        "Các gia đình thương nhân giàu có ở Florence đã dành sự bảo trợ hào phóng cho các nhà điêu khắc Phục hưng.",
        ["toefl", "social-science"]
    ),
    make_card(
        "polyphony", "/pəˈlɪfəni/",
        "(danh từ) âm nhạc phức điệu (nhiều bè giai điệu độc lập vang lên cùng lúc)",
        "Renaissance choral music is celebrated for its rich and interwoven vocal polyphony.",
        "Nhạc hợp xướng thời Phục hưng nổi tiếng với lối viết phức điệu thanh nhạc phong phú và đan quyện.",
        ["toefl", "social-science"]
    ),
    make_card(
        "improvisation", "/ˌɪmprəvaɪˈzeɪʃn/",
        "(danh từ) sự ứng tác, biểu diễn ngẫu hứng trong âm nhạc và sân khấu",
        "Spontaneous melodic improvisation is a defining characteristic of traditional jazz performance.",
        "Sự ứng tác giai điệu ngẫu hứng là đặc trưng cốt lõi của nghệ thuật biểu diễn nhạc jazz truyền thống.",
        ["toefl", "social-science"]
    ),
    make_card(
        "liturgical", "/lɪˈtɜːrdʒɪkl/",
        "(tính từ) thuộc về nghi lễ phụng vụ tôn giáo",
        "Western theater in the Middle Ages evolved partly from liturgical dramas performed in churches.",
        "Sân khấu phương Tây thời Trung cổ đã phát triển một phần từ các vở kịch phụng vụ biểu diễn trong nhà thờ.",
        ["toefl", "social-science"]
    ),
    make_card(
        "secular", "/ˈsekjələr/",
        "(tính từ) thế tục, phi tôn giáo, thuộc về đời sống trần thế",
        "During the sixteenth century, painters increasingly turned from religious themes to secular portraits.",
        "Trong thế kỷ mười sáu, các họa sĩ ngày càng chuyển hướng từ đề tài tôn giáo sang tranh chân dung thế tục.",
        ["toefl", "social-science"]
    ),
    make_card(
        "syncretism", "/ˈsɪŋkrətɪzəm/",
        "(danh từ) sự dung hợp văn hóa hoặc tín ngưỡng khác nhau",
        "Cultural syncretism is evident in festivals that blend indigenous traditions with imported customs.",
        "Sự dung hợp văn hóa thể hiện rõ trong các lễ hội kết hợp truyền thống bản địa với phong tục du nhập.",
        ["toefl", "social-science"]
    ),
]


# ==============================================================================
# DECK 2: IELTS TECH, AI & URBANIZATION (100 cards)
# ==============================================================================
DECK_02_CARDS = [
    # Subtopic 1: Trí tuệ nhân tạo & Tự động hóa (25 cards)
    make_card(
        "algorithmic bias", "/ˌælɡəˈrɪðmɪk ˈbaɪəs/",
        "(cụm danh từ) thiên kiến thuật toán (sai lệch có hệ thống do dữ liệu huấn luyện)",
        "Unchecked algorithmic bias in hiring software can perpetuate workplace inequality.",
        "Thiên kiến thuật toán không được kiểm soát trong phần mềm tuyển dụng có thể kéo dài sự bất bình đẳng nơi làm việc.",
        ["ielts", "technology", "ai"]
    ),
    make_card(
        "neural network", "/ˈnʊrəl ˈnetwɜːrk/",
        "(cụm danh từ) mạng nơ-ron nhân tạo mô phỏng cách hoạt động của não người",
        "A deep neural network can recognize complex patterns in medical imaging with high precision.",
        "Một mạng nơ-ron sâu có thể nhận diện các mẫu phức tạp trong chẩn đoán hình ảnh y khoa với độ chính xác cao.",
        ["ielts", "technology", "ai"]
    ),
    make_card(
        "machine learning", "/məˈʃiːn ˈlɜːrnɪŋ/",
        "(cụm danh từ) học máy (nhánh AI cho phép hệ thống tự học từ dữ liệu)",
        "Financial institutions deploy machine learning models to detect fraudulent credit card activity.",
        "Các tổ chức tài chính triển khai mô hình học máy để phát hiện hoạt động thẻ tín dụng gian lận.",
        ["ielts", "technology", "ai"]
    ),
    make_card(
        "predictive analytics", "/prɪˈdɪktɪv ˌænəˈlɪtɪks/",
        "(cụm danh từ) phân tích dự báo dựa trên dữ liệu lớn và thuật toán",
        "Retailers leverage predictive analytics to anticipate seasonal shifts in consumer demand.",
        "Các nhà bán lẻ tận dụng phân tích dự báo để đón đầu những biến động theo mùa trong nhu cầu tiêu dùng.",
        ["ielts", "technology", "ai"]
    ),
    make_card(
        "autonomous vehicle", "/ɔːˈtɑːnəməs ˈviːəkl/",
        "(cụm danh từ) phương tiện tự hành, xe tự lái",
        "Widespread adoption of the autonomous vehicle requires updated traffic liability laws.",
        "Việc ứng dụng rộng rãi phương tiện tự hành đòi hỏi phải cập nhật luật trách nhiệm giao thông.",
        ["ielts", "technology", "ai"]
    ),
    make_card(
        "natural language processing", "/ˈnætʃrəl ˈlæŋɡwɪdʒ ˈprɑːsesɪŋ/",
        "(cụm danh từ) xử lý ngôn ngữ tự nhiên (công nghệ giúp máy tính hiểu ngôn ngữ con người)",
        "Advances in natural language processing have dramatically improved real-time translation tools.",
        "Những tiến bộ trong xử lý ngôn ngữ tự nhiên đã cải thiện vượt bậc các công cụ dịch thuật thời gian thực.",
        ["ielts", "technology", "ai"]
    ),
    make_card(
        "computational power", "/ˌkɑːmpjuˈteɪʃənl ˈpaʊər/",
        "(cụm danh từ) năng lực tính toán, sức mạnh xử lý của hệ thống máy tính",
        "Training large-scale foundation models demands immense computational power and energy.",
        "Việc huấn luyện các mô hình nền tảng quy mô lớn đòi hỏi năng lực tính toán và năng lượng khổng lồ.",
        ["ielts", "technology", "ai"]
    ),
    make_card(
        "humanoid robot", "/ˈhjuːmənɔɪd ˈroʊbɑːt/",
        "(cụm danh từ) robot hình người",
        "Engineers designed a humanoid robot capable of assisting elderly patients with daily chores.",
        "Các kỹ sư đã thiết kế một robot hình người có khả năng hỗ trợ bệnh nhân cao tuổi làm việc nhà hàng ngày.",
        ["ielts", "technology", "ai"]
    ),
    make_card(
        "generative intelligence", "/ˈdʒenərətɪv ɪnˈtelɪdʒəns/",
        "(cụm danh từ) trí tuệ nhân tạo tạo sinh (có khả năng tạo văn bản, hình ảnh, mã nguồn mới)",
        "Creative industries are grappling with copyright questions raised by generative intelligence.",
        "Các ngành công nghiệp sáng tạo đangật lộn với những câu hỏi bản quyền do trí tuệ tạo sinh đặt ra.",
        ["ielts", "technology", "ai"]
    ),
    make_card(
        "automation", "/ˌɔːtəˈmeɪʃn/",
        "(danh từ) sự tự động hóa quy trình sản xuất hoặc dịch vụ",
        "Industrial automation has boosted factory output while reducing repetitive manual labor.",
        "Tự động hóa công nghiệp đã thúc đẩy sản lượng nhà máy đồng thời giảm bớt lao động chân tay lặp đi lặp lại.",
        ["ielts", "technology", "ai"]
    ),
    make_card(
        "Mechanization", "/ˌmekənəˈzeɪʃn/",
        "(danh từ) sự cơ giới hóa (thay sức người bằng máy móc cơ khí)",
        "The mechanization of agriculture in the twentieth century triggered massive rural-to-urban migration.",
        "Sự cơ giới hóa nông nghiệp trong thế kỷ hai mươi đã thúc đẩy làn sóng di cư lớn từ nông thôn ra thành thị.",
        ["ielts", "technology", "ai"]
    ),
    make_card(
        "cybernetics", "/ˌsaɪbərˈnetɪks/",
        "(danh từ) điều khiển học (nghiên cứu hệ thống điều khiển và giao tiếp ở máy móc và sinh vật)",
        "Research in cybernetics has paved the way for mind-controlled prosthetic limbs.",
        "Nghiên cứu về điều khiển học đã mở đường cho các chi giả điều khiển bằng tín hiệu não bộ.",
        ["ielts", "technology", "ai"]
    ),
    make_card(
        "turing test", "/ˈtʊrɪŋ test/",
        "(cụm danh từ) phép thử Turing (đánh giá khả năng máy móc thể hiện trí thông minh giống người)",
        "Passing the Turing test was once considered the ultimate milestone of artificial intelligence.",
        "Vượt qua phép thử Turing từng được xem là cột mốc tối thượng của trí tuệ nhân tạo.",
        ["ielts", "technology", "ai"]
    ),
    make_card(
        "sentient", "/ˈsenʃnt/",
        "(tính từ) có tri giác, có khả năng cảm nhận và ý thức",
        "Most computer scientists agree that current language models are far from becoming sentient.",
        "Hầu hết các nhà khoa học máy tính đồng ý rằng các mô hình ngôn ngữ hiện tại còn lâu mới trở nên có tri giác.",
        ["ielts", "technology", "ai"]
    ),
    make_card(
        "anthropomorphism", "/ˌænθrəpəˈmɔːrfɪzəm/",
        "(danh từ) sự nhân cách hóa (gán đặc điểm, cảm xúc con người cho máy móc/động vật)",
        "Conversational chatbots encourage anthropomorphism, leading users to trust machines like friends.",
        "Các chatbot hội thoại khuyến khích tâm lý nhân cách hóa, khiến người dùng tin tưởng máy móc như bạn bè.",
        ["ielts", "technology", "ai"]
    ),
    make_card(
        "deepfake", "/ˈdiːpfeɪk/",
        "(danh từ) video hoặc âm thanh giả mạo tinh vi bằng trí tuệ nhân tạo",
        "Media literacy programs teach citizens how to spot a manipulated political deepfake.",
        "Các chương trình hiểu biết truyền thông hướng dẫn công dân cách nhận diện video deepfake chính trị bị thao túng.",
        ["ielts", "technology", "ai"]
    ),
    make_card(
        "biometric authentication", "/ˌbaɪoʊˈmetrɪk ɔːˌθentɪˈkeɪʃn/",
        "(cụm danh từ) xác thực sinh trắc học (bằng vân tay, khuôn mặt, mống mắt)",
        "Airports increasingly rely on biometric authentication to expedite passenger boarding.",
        "Các sân bay ngày càng dựa vào xác thực sinh trắc học để đẩy nhanh quá trình lên máy bay của hành khách.",
        ["ielts", "technology", "ai"]
    ),
    make_card(
        "augmented reality", "/ɔːɡˈmentɪd riˈæləti/",
        "(cụm danh từ) thực tế tăng cường (lồng ghép hình ảnh ảo vào thế giới thực)",
        "Surgeons use augmented reality headsets to visualize internal anatomy during complex operations.",
        "Các bác sĩ phẫu thuật sử dụng kính thực tế tăng cường để quan sát giải phẫu bên trong suốt ca mổ phức tạp.",
        ["ielts", "technology", "ai"]
    ),
    make_card(
        "virtual reality", "/ˈvɜːrtʃuəl riˈæləti/",
        "(cụm danh từ) thực tế ảo (môi trường mô phỏng hoàn toàn bằng máy tính)",
        "Immersive virtual reality simulations allow pilots to practice emergency landings safely.",
        "Các mô phỏng thực tế ảo nhập vai cho phép phi công luyện tập hạ cánh khẩn cấp một cách an toàn.",
        ["ielts", "technology", "ai"]
    ),
    make_card(
        "cloud computing", "/klaʊd kəmˈpjuːtɪŋ/",
        "(cụm danh từ) điện toán đám mây",
        "Scalable cloud computing enables startups to deploy global applications without owning servers.",
        "Điện toán đám mây có khả năng mở rộng giúp các công ty khởi nghiệp triển khai ứng dụng toàn cầu mà không cần sở hữu máy chủ.",
        ["ielts", "technology", "ai"]
    ),
    make_card(
        "edge computing", "/edʒ kəmˈpjuːtɪŋ/",
        "(cụm danh từ) điện toán biên (xử lý dữ liệu ngay tại thiết bị thu thập để giảm độ trễ)",
        "Autonomous cars depend on edge computing to make split-second braking decisions.",
        "Xe tự hành phụ thuộc vào điện toán biên để đưa ra quyết định phanh trong tích tắc.",
        ["ielts", "technology", "ai"]
    ),
    make_card(
        "quantum computing", "/ˈkwɑːntəm kəmˈpjuːtɪŋ/",
        "(cụm danh từ) điện toán lượng tử",
        "Breakthroughs in quantum computing could revolutionize molecular drug discovery.",
        "Những đột phá trong điện toán lượng tử có thể cách mạng hóa việc khám phá thuốc ở cấp độ phân tử.",
        ["ielts", "technology", "ai"]
    ),
    make_card(
        "interoperability", "/ˌɪntərˌɑːpərəˈbɪləti/",
        "(danh từ) khả năng tương tác và trao đổi dữ liệu trơn tru giữa các hệ thống khác nhau",
        "Lack of interoperability between hospital databases often delays patient care.",
        "Sự thiếu hụt khả năng tương tác giữa cơ sở dữ liệu của các bệnh viện thường làm chậm trễ việc chăm sóc bệnh nhân.",
        ["ielts", "technology", "ai"]
    ),
    make_card(
        "scalability", "/ˌskeɪləˈbɪləti/",
        "(danh từ) khả năng mở rộng quy mô hệ thống mà vẫn đảm bảo hiệu năng",
        "Software architects prioritized scalability so the platform could handle millions of concurrent users.",
        "Các kiến trúc sư phần mềm ưu tiên khả năng mở rộng để nền tảng có thể xử lý hàng triệu người dùng đồng thời.",
        ["ielts", "technology", "ai"]
    ),
    make_card(
        "technological obsolescence", "/ˌteknəˈlɑːdʒɪkl ˌɑːbsəˈlesns/",
        "(cụm danh từ) sự lỗi thời về công nghệ",
        "Rapid innovation accelerates technological obsolescence, generating vast amounts of electronic waste.",
        "Sự đổi mới nhanh chóng đẩy nhanh tình trạng lỗi thời công nghệ, tạo ra lượng lớn rác thải điện tử.",
        ["ielts", "technology", "ai"]
    ),

    # Subtopic 2: Quy hoạch đô thị & Hạ tầng thông minh (25 cards)
    make_card(
        "urban sprawl", "/ˈɜːrbən sprɔːl/",
        "(cụm danh từ) sự đô thị hóa tràn lan, mở rộng đô thị thiếu kiểm soát ra vùng ven",
        "Unchecked urban sprawl consumes valuable farmland and increases commuter dependence on cars.",
        "Sự đô thị hóa tràn lan mất kiểm soát làm tiêu hao đất nông nghiệp quý giá và tăng sự phụ thuộc vào ô tô của người đi làm.",
        ["ielts", "urbanization"]
    ),
    make_card(
        "gentrification", "/ˌdʒentrɪfɪˈkeɪʃn/",
        "(danh từ) sự chỉnh trang đô thị làm tăng giá thuê nhà và đẩy cư dân nghèo rời đi",
        "While gentrification revitalizes old neighborhoods, it often displaces long-term low-income residents.",
        "Mặc dù quá trình chỉnh trang đô thị làm hồi sinh các khu phố cũ, nó thường đẩy những cư dân thu nhập thấp lâu năm phải rời đi.",
        ["ielts", "urbanization"]
    ),
    make_card(
        "megacity", "/ˈmeɡəsɪti/",
        "(danh từ) siêu đô thị (thành phố có trên 10 triệu dân)",
        "Managing waste and clean water supply is a monumental challenge for any modern megacity.",
        "Quản lý rác thải và cung cấp nước sạch là thách thức khổng lồ đối với bất kỳ siêu đô thị hiện đại nào.",
        ["ielts", "urbanization"]
    ),
    make_card(
        "conurbation", "/ˌkɑːnɜːrˈbeɪʃn/",
        "(danh từ) chùm đô thị, vùng đại đô thị liên kết nhiều thành phố liền kề",
        "The Tokyo-Yokohama conurbation forms one of the most densely populated regions on Earth.",
        "Chùm đô thị Tokyo-Yokohama tạo nên một trong những khu vực đông dân nhất trên Trái Đất.",
        ["ielts", "urbanization"]
    ),
    make_card(
        "municipal infrastructure", "/mjuːˈnɪsɪpl ˈɪnfrəstrʌktʃər/",
        "(cụm danh từ) cơ sở hạ tầng đô thị (đường sá, cấp thoát nước, điện lưới thành phố)",
        "Aging municipal infrastructure requires billions of dollars in urgent structural repairs.",
        "Cơ sở hạ tầng đô thị đang xuống cấp đòi hỏi hàng tỷ đô la để sửa chữa kết cấu khẩn cấp.",
        ["ielts", "urbanization"]
    ),
    make_card(
        "traffic congestion", "/ˈtræfɪk kənˈdʒestʃən/",
        "(cụm danh từ) tình trạng ùn tắc giao thông",
        "Congestion pricing schemes have proven effective in curbing downtown traffic congestion.",
        "Các chương trình thu phí chống ùn tắc đã chứng minh hiệu quả trong việc kiềm chế nạn kẹt xe ở trung tâm thành phố.",
        ["ielts", "urbanization"]
    ),
    make_card(
        "smart grid", "/smɑːrt ɡrɪd/",
        "(cụm danh từ) lưới điện thông minh (tự động tối ưu hóa phân phối và tiêu thụ điện)",
        "Integrating solar rooftops into a citywide smart grid prevents summer blackouts.",
        "Việc tích hợp điện mặt trời áp mái vào lưới điện thông minh toàn thành phố giúp ngăn ngừa tình trạng mất điện mùa hè.",
        ["ielts", "urbanization"]
    ),
    make_card(
        "transit-oriented development", "/ˈtrænzɪt ˈɔːrientɪd dɪˈveləpmənt/",
        "(cụm danh từ) phát triển đô thị định hướng giao thông công cộng",
        "Transit-oriented development clusters housing and shops within walking distance of rail stations.",
        "Phát triển đô thị định hướng giao thông công cộng quy tụ nhà ở và cửa hàng trong bán kính đi bộ quanh nhà ga.",
        ["ielts", "urbanization"]
    ),
    make_card(
        "zoning regulation", "/ˈzoʊnɪŋ ˌreɡjuˈleɪʃn/",
        "(cụm danh từ) quy định phân vùng quy hoạch sử dụng đất đô thị",
        "Reforming strict single-family zoning regulations can help alleviate the housing shortage.",
        "Cải cách các quy định phân vùng nhà ở đơn lập khắt khe có thể giúp giảm bớt tình trạng thiếu hụt nhà ở.",
        ["ielts", "urbanization"]
    ),
    make_card(
        "affordable housing", "/əˈfɔːrdəbl ˈhaʊzɪŋ/",
        "(cụm danh từ) nhà ở vừa túi tiền, nhà ở xã hội",
        "Municipal authorities mandated that new residential towers allocate twenty percent to affordable housing.",
        "Chính quyền thành phố yêu cầu các tòa tháp dân cư mới phải dành hai mươi phần trăm cho nhà ở vừa túi tiền.",
        ["ielts", "urbanization"]
    ),
    make_card(
        "urban heat island", "/ˈɜːrbən hiːt ˈaɪlənd/",
        "(cụm danh từ) hiệu ứng đảo nhiệt đô thị (khu vực nội đô nóng hơn vùng ngoại ô)",
        "Planting tree canopies and installing green roofs help counteract the urban heat island effect.",
        "Trồng cây che phủ và lắp đặt mái nhà xanh giúp chống lại hiệu ứng đảo nhiệt đô thị.",
        ["ielts", "urbanization"]
    ),
    make_card(
        "pedestrianization", "/pəˌdestriənəˈzeɪʃn/",
        "(danh từ) việc phố đi bộ hóa (cấm phương tiện cơ giới để dành không gian cho người đi bộ)",
        "The pedestrianization of the historic city center boosted foot traffic for local cafes.",
        "Việc chuyển đổi trung tâm phố cổ thành khu đi bộ đã làm tăng lượng khách ghé thăm các quán cà phê địa phương.",
        ["ielts", "urbanization"]
    ),
    make_card(
        "commuter belt", "/kəˈmjuːtər belt/",
        "(cụm danh từ) vành đai ngoại ô nơi người dân sinh sống và đi làm hàng ngày vào trung tâm",
        "High-speed commuter trains have expanded the city's commuter belt into neighboring provinces.",
        "Các tuyến tàu ngoại ô tốc độ cao đã mở rộng vành đai đi làm của thành phố sang các tỉnh lân cận.",
        ["ielts", "urbanization"]
    ),
    make_card(
        "satellite town", "/ˈsætəlaɪt taʊn/",
        "(cụm danh từ) đô thị vệ tinh",
        "Developing self-sufficient satellite towns relieves population pressure on the capital.",
        "Phát triển các đô thị vệ tinh tự chủ giúp giảm áp lực dân số lên thủ đô.",
        ["ielts", "urbanization"]
    ),
    make_card(
        "retrofitting", "/ˈretroʊfɪtɪŋ/",
        "(danh từ) việc nâng cấp, cải tạo công trình cũ bằng công nghệ mới (tiết kiệm năng lượng/chống động đất)",
        "Thermal retrofitting of older apartment blocks can cut heating energy consumption in half.",
        "Việc cải tạo cách nhiệt cho các khu chung cư cũ có thể cắt giảm một nửa lượng năng lượng sưởi ấm.",
        ["ielts", "urbanization"]
    ),
    make_card(
        "mixed-use development", "/ˌmɪkst ˈjuːs dɪˈveləpmənt/",
        "(cụm danh từ) khu phức hợp đa chức năng (kết hợp nhà ở, văn phòng và thương mại)",
        "Mixed-use development reduces the need for long commutes by placing workplaces near homes.",
        "Khu phức hợp đa chức năng giảm nhu cầu đi lại xa nhờ bố trí nơi làm việc gần nhà ở.",
        ["ielts", "urbanization"]
    ),
    make_card(
        "civic amenity", "/ˈsɪvɪk əˈmenəti/",
        "(cụm danh từ) tiện ích công cộng phục vụ dân sinh (công viên, thư viện, trung tâm thể thao)",
        "Well-maintained parks and public libraries are essential civic amenities in any livable city.",
        "Công viên được chăm sóc tốt và thư viện công cộng là những tiện ích dân sinh thiết yếu ở bất kỳ thành phố đáng sống nào.",
        ["ielts", "urbanization"]
    ),
    make_card(
        "shantytown", "/ˈʃæntitaʊn/",
        "(danh từ) khu ổ chuột tự phát ở ven đô thị",
        "Rapid industrialization without adequate housing policies often leads to the growth of shantytowns.",
        "Công nghiệp hóa nhanh chóng mà thiếu chính sách nhà ở thỏa đáng thường dẫn đến sự hình thành các khu ổ chuột.",
        ["ielts", "urbanization"]
    ),
    make_card(
        "urban renewal", "/ˈɜːrbən rɪˈnuːəl/",
        "(cụm danh từ) quy hoạch tái thiết, chỉnh trang đô thị",
        "The waterfront urban renewal project transformed abandoned docks into a vibrant cultural district.",
        "Dự án tái thiết đô thị ven sông đã biến những bến cảng bỏ hoang thành một khu văn hóa sôi động.",
        ["ielts", "urbanization"]
    ),
    make_card(
        "population density", "/ˌpɑːpjuˈleɪʃn ˈdensəti/",
        "(cụm danh từ) mật độ dân số",
        "High population density makes underground metro systems economically viable.",
        "Mật độ dân số cao giúp các hệ thống tàu điện ngầm có tính khả thi về mặt kinh tế.",
        ["ielts", "urbanization"]
    ),
    make_card(
        "greenbelt", "/ˈɡriːnbelt/",
        "(danh từ) vành đai xanh bao quanh đô thị để hạn chế xây dựng tràn lan",
        "Strict laws protect the metropolitan greenbelt from commercial real estate encroachment.",
        "Luật pháp nghiêm ngặt bảo vệ vành đai xanh đô thị khỏi sự lấn chiếm của bất động sản thương mại.",
        ["ielts", "urbanization"]
    ),
    make_card(
        "micro-mobility", "/ˈmaɪkroʊ moʊˈbɪləti/",
        "(danh từ) phương tiện di chuyển cá nhân cỡ nhỏ trong đô thị (xe đạp điện, scooter điện)",
        "Dedicated bike lanes have encouraged the safe adoption of micro-mobility solutions.",
        "Các làn đường dành riêng cho xe đạp đã khuyến khích việc áp dụng an toàn các giải pháp di chuyển cỡ nhỏ.",
        ["ielts", "urbanization"]
    ),
    make_card(
        "brownfield site", "/ˈbraʊnfiːld saɪt/",
        "(cụm danh từ) khu đất công nghiệp cũ được cải tạo để tái phát triển đô thị",
        "Building new housing on a remediated brownfield site preserves untouched rural landscapes.",
        "Xây dựng nhà ở mới trên khu đất công nghiệp cũ đã xử lý ô nhiễm giúp bảo tồn cảnh quan nông thôn nguyên sơ.",
        ["ielts", "urbanization"]
    ),
    make_card(
        "spatial inequality", "/ˈspeɪʃl ˌɪnɪˈkwɑːləti/",
        "(cụm danh từ) bất bình đẳng không gian (chênh lệch chất lượng sống và hạ tầng giữa các khu vực)",
        "Uneven investment in public transit exacerbates spatial inequality between wealthy and poorer districts.",
        "Đầu tư không đồng đều vào giao thông công cộng làm trầm trọng thêm sự bất bình đẳng không gian giữa quận giàu và quận nghèo.",
        ["ielts", "urbanization"]
    ),
    make_card(
        "autonomous transit", "/ɔːˈtɑːnəməs ˈtrænzɪt/",
        "(cụm danh từ) hệ thống giao thông công cộng tự hành (tàu điện/xe buýt không người lái)",
        "Driverless metro lines demonstrate the reliability of autonomous transit in high-density cities.",
        "Các tuyến tàu điện ngầm không người lái chứng minh độ tin cậy của giao thông công cộng tự hành tại các thành phố mật độ cao.",
        ["ielts", "urbanization"]
    ),

    # Subtopic 3: An ninh mạng & Quyền riêng tư số (25 cards)
    make_card(
        "data breach", "/ˈdeɪtə briːtʃ/",
        "(cụm danh từ) vụ rò rỉ, xâm phạm dữ liệu bảo mật",
        "The massive data breach exposed the personal records of over ten million customers.",
        "Vụ rò rỉ dữ liệu quy mô lớn đã làm lộ hồ sơ cá nhân của hơn mười triệu khách hàng.",
        ["ielts", "cybersecurity"]
    ),
    make_card(
        "end-to-end encryption", "/ˌend tu ˈend ɪnˈkrɪpʃn/",
        "(cụm danh từ) mã hóa đầu cuối (chỉ người gửi và người nhận mới đọc được dữ liệu)",
        "Messaging apps use end-to-end encryption to prevent third parties from intercepting private chats.",
        "Các ứng dụng nhắn tin sử dụng mã hóa đầu cuối để ngăn bên thứ ba chặn đọc các cuộc trò chuyện riêng tư.",
        ["ielts", "cybersecurity"]
    ),
    make_card(
        "surveillance capitalism", "/sərˈveɪləns ˈkæpɪtəlɪzəm/",
        "(cụm danh từ) chủ nghĩa tư bản giám sát (thu thập dữ liệu hành vi cá nhân để trục lợi thương mại)",
        "Critics argue that surveillance capitalism comodifies human experience for targeted advertising.",
        "Giới phê bình lập luận rằng chủ nghĩa tư bản giám sát biến trải nghiệm con người thành hàng hóa phục vụ quảng cáo nhắm mục tiêu.",
        ["ielts", "cybersecurity"]
    ),
    make_card(
        "digital footprint", "/ˈdɪdʒɪtl ˈfʊtprɪnt/",
        "(cụm danh từ) dấu vết số (dữ liệu người dùng để lại khi hoạt động trên Internet)",
        "Every search query and social media post contributes to an individual's permanent digital footprint.",
        "Mỗi truy vấn tìm kiếm và bài đăng mạng xã hội đều góp phần tạo nên dấu vết số vĩnh viễn của một cá nhân.",
        ["ielts", "cybersecurity"]
    ),
    make_card(
        "ransomware", "/ˈrænsəmwer/",
        "(danh từ) mã độc tống tiền (khóa dữ liệu nạn nhân để đòi tiền chuộc)",
        "A sophisticated ransomware attack temporarily paralyzed the hospital's appointment system.",
        "Một cuộc tấn công bằng mã độc tống tiền tinh vi đã làm tê liệt tạm thời hệ thống đặt lịch khám của bệnh viện.",
        ["ielts", "cybersecurity"]
    ),
    make_card(
        "phishing", "/ˈfɪʃɪŋ/",
        "(danh từ) hình thức tấn công giả mạo qua email/tin nhắn để đánh cắp thông tin nhạy cảm",
        "Employees received mandatory training on how to identify deceptive phishing emails.",
        "Nhân viên được đào tạo bắt buộc về cách nhận biết các email lừa đảo giả mạo.",
        ["ielts", "cybersecurity"]
    ),
    make_card(
        "cyber espionage", "/ˈsaɪbər ˈespiənɑːʒ/",
        "(cụm danh từ) gián điệp mạng (đánh cắp bí mật nhà nước hoặc công nghệ qua không gian mạng)",
        "Defense contractors must guard against state-sponsored cyber espionage targeting proprietary designs.",
        "Các nhà thầu quốc phòng phải cảnh giác trước hoạt động gián điệp mạng nhằm vào các thiết kế độc quyền.",
        ["ielts", "cybersecurity"]
    ),
    make_card(
        "echo chamber", "/ˈekoʊ ˈtʃeɪmbər/",
        "(cụm danh từ) buồng vang thông tin (môi trường mạng nơi người dùng chỉ tiếp xúc với quan điểm giống mình)",
        "Recommendation algorithms can trap users inside an ideological echo chamber.",
        "Các thuật toán đề xuất có thể giam giữ người dùng bên trong một buồng vang tư tưởng.",
        ["ielts", "cybersecurity"]
    ),
    make_card(
        "disinformation", "/ˌdɪsɪnfərˈmeɪʃn/",
        "(danh từ) thông tin sai lệch được tung ra có chủ đích nhằm đánh lạc hướng dư luận",
        "Automated bot networks amplified political disinformation ahead of the national election.",
        "Các mạng lưới tài khoản ảo tự động đã khuếch đại thông tin sai lệch có chủ đích trước thềm cuộc bầu cử quốc gia.",
        ["ielts", "cybersecurity"]
    ),
    make_card(
        "anonymity", "/ˌænəˈnɪməti/",
        "(danh từ) tính ẩn danh trên không gian mạng",
        "While online anonymity protects whistleblowers, it can also embolden cyberbullies.",
        "Mặc dù tính ẩn danh trực tuyến bảo vệ người tố giác, nó cũng có thể tiếp tay cho những kẻ bắt nạt qua mạng.",
        ["ielts", "cybersecurity"]
    ),
    make_card(
        "data sovereignty", "/ˈdeɪtə ˈsɑːvrənti/",
        "(cụm danh từ) chủ quyền dữ liệu (nguyên tắc dữ liệu thu thập tại quốc gia nào phải tuân thủ luật quốc gia đó)",
        "Strict data sovereignty laws require multinational tech firms to store citizen data on local servers.",
        "Luật chủ quyền dữ liệu nghiêm ngặt yêu cầu các tập đoàn công nghệ đa quốc gia phải lưu trữ dữ liệu công dân trên máy chủ nội địa.",
        ["ielts", "cybersecurity"]
    ),
    make_card(
        "two-factor authentication", "/ˌtuː ˈfæktər ɔːˌθentɪˈkeɪʃn/",
        "(cụm danh từ) xác thực hai yếu tố",
        "Enabling two-factor authentication significantly reduces the risk of unauthorized account access.",
        "Việc bật xác thực hai yếu tố làm giảm đáng kể nguy cơ truy cập tài khoản trái phép.",
        ["ielts", "cybersecurity"]
    ),
    make_card(
        "zero-day vulnerability", "/ˈzɪroʊ deɪ ˌvʌlnərəˈbɪləti/",
        "(cụm danh từ) lỗ hổng bảo mật chưa từng được biết đến hoặc chưa có bản vá",
        "Security researchers raced to patch the zero-day vulnerability before hackers could exploit it.",
        "Các nhà nghiên cứu bảo mật đã chạy đua để vá lỗ hổng zero-day trước khi tin tặc kịp khai thác.",
        ["ielts", "cybersecurity"]
    ),
    make_card(
        "facial recognition", "/ˈfeɪʃl ˌrekəɡˈnɪʃn/",
        "(cụm danh từ) công nghệ nhận diện khuôn mặt",
        "Civil liberties groups have called for a ban on indiscriminate facial recognition in public squares.",
        "Các nhóm bảo vệ quyền tự do dân sự đã kêu gọi cấm sử dụng nhận diện khuôn mặt tràn lan tại các quảng trường công cộng.",
        ["ielts", "cybersecurity"]
    ),
    make_card(
        "net neutrality", "/ˌnet nuːˈtræləti/",
        "(cụm danh từ) tính trung lập của mạng Internet (nhà mạng phải đối xử bình đẳng với mọi lưu lượng dữ liệu)",
        "Advocates of net neutrality warn that telecom giants should not throttle competing streaming services.",
        "Những người ủng hộ tính trung lập mạng cảnh báo rằng các gã khổng lồ viễn thông không được bóp băng thông của các dịch vụ phát trực tuyến đối thủ.",
        ["ielts", "cybersecurity"]
    ),
    make_card(
        "algorithmic transparency", "/ˌælɡəˈrɪðmɪk trænsˈpærənsi/",
        "(cụm danh từ) tính minh bạch của thuật toán",
        "Regulators are demanding greater algorithmic transparency from credit-scoring platforms.",
        "Các cơ quan quản lý đang yêu cầu tính minh bạch thuật toán cao hơn từ các nền tảng chấm điểm tín dụng.",
        ["ielts", "cybersecurity"]
    ),
    make_card(
        "filter bubble", "/ˈfɪltər ˈbʌbl/",
        "(cụm danh từ) bong bóng bộ lọc (sự cô lập thông tin do thuật toán cá nhân hóa tạo ra)",
        "Personalized news feeds create a filter bubble that shields readers from opposing viewpoints.",
        "Bảng tin được cá nhân hóa tạo ra một bong bóng bộ lọc che chắn độc giả khỏi những góc nhìn trái chiều.",
        ["ielts", "cybersecurity"]
    ),
    make_card(
        "cryptographic", "/ˌkrɪptəˈɡræfɪk/",
        "(tính từ) thuộc về mật mã học, bảo mật mã hóa",
        "Digital currencies rely on cryptographic protocols to verify transactions without a central bank.",
        "Tiền kỹ thuật số dựa vào các giao thức mật mã học để xác minh giao dịch mà không cần ngân hàng trung ương.",
        ["ielts", "cybersecurity"]
    ),
    make_card(
        "decentralized", "/ˌdiːˈsentrəlaɪzd/",
        "(tính từ) phi tập trung (không phụ thuộc vào một máy chủ hay cơ quan kiểm soát duy nhất)",
        "A decentralized storage network distributes encrypted file fragments across thousands of nodes.",
        "Một mạng lưu trữ phi tập trung phân tán các mảnh tệp đã mã hóa qua hàng nghìn nút mạng.",
        ["ielts", "cybersecurity"]
    ),
    make_card(
        "immutable ledger", "/ɪˈmjuːtəbl ˈledʒər/",
        "(cụm danh từ) sổ cái bất biến (dữ liệu một khi đã ghi nhận thì không thể sửa đổi)",
        "Supply chain managers use an immutable ledger to track the provenance of pharmaceutical shipments.",
        "Các nhà quản lý chuỗi cung ứng sử dụng sổ cái bất biến để truy xuất nguồn gốc các lô hàng dược phẩm.",
        ["ielts", "cybersecurity"]
    ),
    make_card(
        "identity theft", "/aɪˈdentəti θeft/",
        "(cụm danh từ) hành vi đánh cắp danh tính trực tuyến",
        "Shredding financial documents and using strong passwords help prevent identity theft.",
        "Hủy tài liệu tài chính và sử dụng mật khẩu mạnh giúp ngăn ngừa nạn đánh cắp danh tính.",
        ["ielts", "cybersecurity"]
    ),
    make_card(
        "intrusive tracking", "/ɪnˈtruːsɪv ˈtrækɪŋ/",
        "(cụm danh từ) việc theo dõi hành vi người dùng một cách xâm phạm quyền riêng tư",
        "Modern web browsers now block third-party cookies to curb intrusive tracking.",
        "Các trình duyệt web hiện đại ngày nay chặn cookie của bên thứ ba để hạn chế việc theo dõi xâm phạm quyền riêng tư.",
        ["ielts", "cybersecurity"]
    ),
    make_card(
        "informed consent", "/ɪnˈfɔːrmd kənˈsent/",
        "(cụm danh từ) sự đồng thuận có hiểu biết (của người dùng/bệnh nhân sau khi được giải thích rõ)",
        "Opaque terms of service rarely constitute genuine informed consent from everyday users.",
        "Các điều khoản dịch vụ mập mờ hiếm khi tạo nên sự đồng thuận có hiểu biết thực sự từ người dùng phổ thông.",
        ["ielts", "cybersecurity"]
    ),
    make_card(
        "content moderation", "/ˈkɑːntent ˌmɑːdəˈreɪʃn/",
        "(cụm danh từ) sự kiểm duyệt nội dung trên các nền tảng mạng xã hội",
        "Social media platforms face intense scrutiny over how they balance free speech and content moderation.",
        "Các nền tảng mạng xã hội đối mặt với sự giám sát gắt gao về cách cân bằng giữa tự do ngôn luận và kiểm duyệt nội dung.",
        ["ielts", "cybersecurity"]
    ),
    make_card(
        "digital literacy", "/ˈdɪdʒɪtl ˈlɪtərəsi/",
        "(cụm danh từ) năng lực số, kỹ năng hiểu và sử dụng công nghệ số an toàn, hiệu quả",
        "Incorporating digital literacy into school curricula empowers students to evaluate online sources critically.",
        "Đưa năng lực số vào chương trình học phổ thông trao quyền cho học sinh đánh giá các nguồn tin trực tuyến một cách có tư duy phản biện.",
        ["ielts", "cybersecurity"]
    ),

    # Subtopic 4: Chuyển đổi số & Tương lai việc làm (25 cards)
    make_card(
        "digital divide", "/ˈdɪdʒɪtl dɪˈvaɪd/",
        "(cụm danh từ) khoảng cách số (sự chênh lệch trong khả năng tiếp cận công nghệ và Internet)",
        "Expanding rural broadband access is vital for bridging the socioeconomic digital divide.",
        "Mở rộng kết nối băng thông rộng ở nông thôn là điều sống còn để thu hẹp khoảng cách số về kinh tế xã hội.",
        ["ielts", "future-of-work"]
    ),
    make_card(
        "gig economy", "/ˈɡɪɡ iˌkɑːnəmi/",
        "(cụm danh từ) nền kinh tế việc làm tự do/ngắn hạn qua nền tảng số",
        "While the gig economy offers flexible hours, workers often lack health insurance and paid leave.",
        "Dù nền kinh tế việc làm tự do mang lại giờ giấc linh hoạt, người lao động thường thiếu bảo hiểm y tế và nghỉ phép có lương.",
        ["ielts", "future-of-work"]
    ),
    make_card(
        "telecommuting", "/ˈtelɪkəˌmjuːtɪŋ/",
        "(danh từ) hình thức làm việc từ xa qua mạng viễn thông và Internet",
        "Widespread telecommuting has reduced rush-hour emissions and reshaped commercial real estate demand.",
        "Hình thức làm việc từ xa phổ biến đã làm giảm khí thải giờ cao điểm và định hình lại nhu cầu bất động sản thương mại.",
        ["ielts", "future-of-work"]
    ),
    make_card(
        "upskilling", "/ˈʌpskɪlɪŋ/",
        "(danh từ) việc nâng cao kỹ năng chuyên môn để thích ứng với công nghệ mới",
        "Continuous upskilling is essential for employees whose routine tasks are being automated.",
        "Việc nâng cao kỹ năng liên tục là điều thiết yếu đối với những nhân viên có công việc lặp lại đang bị tự động hóa.",
        ["ielts", "future-of-work"]
    ),
    make_card(
        "reskilling", "/ˌriːˈskɪlɪŋ/",
        "(danh từ) việc đào tạo lại kỹ năng mới để chuyển đổi sang nghề nghiệp khác",
        "Government subsidies support reskilling programs for coal miners transitioning to clean energy jobs.",
        "Trợ cấp chính phủ hỗ trợ các chương trình đào tạo lại kỹ năng cho thợ mỏ than chuyển sang công việc năng lượng sạch.",
        ["ielts", "future-of-work"]
    ),
    make_card(
        "disruptive innovation", "/dɪsˈrʌptɪv ˌɪnəˈveɪʃn/",
        "(cụm danh từ) đổi mới mang tính đột phá, làm thay đổi hoàn toàn thị trường truyền thống",
        "Digital streaming was a disruptive innovation that rendered physical video rental stores obsolete.",
        "Phát trực tuyến kỹ thuật số là một đổi mới đột phá khiến các cửa hàng cho thuê băng đĩa vật lý trở nên lỗi thời.",
        ["ielts", "future-of-work"]
    ),
    make_card(
        "paradigm shift", "/ˈpærədaɪm ʃɪft/",
        "(cụm danh từ) sự chuyển dịch hệ hình, sự thay đổi căn bản trong cách tư duy và vận hành",
        "Cloud-based collaboration tools have triggered a paradigm shift in corporate workplace culture.",
        "Các công cụ cộng tác trên nền tảng đám mây đã tạo ra bước chuyển dịch căn bản trong văn hóa làm việc doanh nghiệp.",
        ["ielts", "future-of-work"]
    ),
    make_card(
        "structural unemployment", "/ˈstrʌktʃərəl ˌʌnɪmˈplɔɪmənt/",
        "(cụm danh từ) thất nghiệp cơ cấu (do kỹ năng người lao động không còn khớp với nhu cầu công nghệ mới)",
        "Rapid AI deployment could exacerbate structural unemployment among clerical workers.",
        "Việc triển khai AI nhanh chóng có thể làm trầm trọng thêm tình trạng thất nghiệp cơ cấu ở nhóm nhân viên văn phòng.",
        ["ielts", "future-of-work"]
    ),
    make_card(
        "knowledge economy", "/ˈnɑːlɪdʒ iˌkɑːnəmi/",
        "(cụm danh từ) nền kinh tế tri thức (dựa trên chất xám và công nghệ thay vì khai thác tài nguyên)",
        "Universities and research hubs are the primary engines driving a modern knowledge economy.",
        "Các trường đại học và trung tâm nghiên cứu là động lực chính thúc đẩy nền kinh tế tri thức hiện đại.",
        ["ielts", "future-of-work"]
    ),
    make_card(
        "universal basic income", "/ˌjuːnɪˈvɜːrsl ˈbeɪsɪk ˈɪnkʌm/",
        "(cụm danh từ) thu nhập cơ bản phổ quát (khoản tiền định kỳ nhà nước cấp cho mọi công dân)",
        "Economists debate whether a universal basic income could cushion workers displaced by robotics.",
        "Các nhà kinh tế tranh luận liệu thu nhập cơ bản phổ quát có thể làm tấm đệm an sinh cho lao động bị thay thế bởi robot hay không.",
        ["ielts", "future-of-work"]
    ),
    make_card(
        "digital nomad", "/ˈdɪdʒɪtl ˈnoʊmæd/",
        "(cụm danh từ) người du mục kỹ thuật số (làm việc từ xa qua mạng và di chuyển qua nhiều địa điểm)",
        "Several coastal cities have introduced special visas to attract high-earning digital nomads.",
        "Một số thành phố ven biển đã ban hành thị thực đặc biệt để thu hút những người du mục kỹ thuật số có thu nhập cao.",
        ["ielts", "future-of-work"]
    ),
    make_card(
        "planned obsolescence", "/ˌplænd ˌɑːbsəˈlesns/",
        "(cụm danh từ) sự lỗi thời có tính toán (thiết kế sản phẩm nhanh hỏng để buộc người mua nâng cấp)",
        "Right-to-repair legislation aims to combat planned obsolescence in consumer electronics.",
        "Luật quyền được sửa chữa hướng tới việc chống lại chiến lược lỗi thời có tính toán trong ngành điện tử tiêu dùng.",
        ["ielts", "future-of-work"]
    ),
    make_card(
        "fintech", "/ˈfɪntek/",
        "(danh từ) công nghệ tài chính (Financial Technology)",
        "Mobile fintech applications have brought banking services to millions of unbanked citizens.",
        "Các ứng dụng công nghệ tài chính trên di động đã mang dịch vụ ngân hàng đến với hàng triệu người dân chưa có tài khoản ngân hàng.",
        ["ielts", "future-of-work"]
    ),
    make_card(
        "e-governance", "/ˈiː ɡʌvərnəns/",
        "(danh từ) quản trị điện tử, chính phủ điện tử phục vụ công dân trực tuyến",
        "Implementing transparent e-governance reduces bureaucratic delays and curbs petty corruption.",
        "Việc triển khai quản trị điện tử minh bạch giúp giảm sự chậm trễ quan liêu và hạn chế tham nhũng vặt.",
        ["ielts", "future-of-work"]
    ),
    make_card(
        "platform capitalism", "/ˈplætfɔːrm ˈkæpɪtəlɪzəm/",
        "(cụm danh từ) chủ nghĩa tư bản nền tảng (mô hình kinh doanh thống trị bởi các nền tảng số trung gian)",
        "Under platform capitalism, digital intermediaries extract commission from every peer-to-peer service.",
        "Dưới mô hình tư bản nền tảng, các trung gian kỹ thuật số thu hoa hồng từ mọi dịch vụ kết nối ngang hàng.",
        ["ielts", "future-of-work"]
    ),
    make_card(
        "algorithmic management", "/ˌælɡəˈrɪðmɪk ˈmænɪdʒmənt/",
        "(cụm danh từ) quản lý bằng thuật toán (dùng phần mềm tự động giao việc và chấm điểm hiệu suất lao động)",
        "Delivery couriers often report high stress due to relentless algorithmic management.",
        "Nhân viên giao hàng thường phản ánh mức độ căng thẳng cao do sự quản lý khắc nghiệt bằng thuật toán.",
        ["ielts", "future-of-work"]
    ),
    make_card(
        "technocratic", "/ˌteknəˈkrætɪk/",
        "(tính từ) theo xu hướng kỹ trị (điều hành dựa trên chuyên gia kỹ thuật và dữ liệu)",
        "Relying purely on a technocratic approach may overlook the emotional needs of local communities.",
        "Việc chỉ dựa thuần túy vào cách tiếp cận kỹ trị có thể bỏ qua nhu cầu cảm xúc của các cộng đồng địa phương.",
        ["ielts", "future-of-work"]
    ),
    make_card(
        "hyper-connectivity", "/ˌhaɪpər kənekˈtɪvəti/",
        "(danh từ) tình trạng siêu kết nối (luôn trực tuyến 24/7 qua các thiết bị thông minh)",
        "Workplace hyper-connectivity has blurred the boundary between professional duty and private leisure.",
        "Tình trạng siêu kết nối nơi làm việc đã làm mờ ranh giới giữa trách nhiệm công việc và thời gian nghỉ ngơi cá nhân.",
        ["ielts", "future-of-work"]
    ),
    make_card(
        "attention economy", "/əˈtenʃn iˌkɑːnəmi/",
        "(cụm danh từ) nền kinh tế sự chú ý (coi sự tập trung của người dùng là tài nguyên khan hiếm để khai thác)",
        "In the attention economy, apps are engineered with infinite scroll to maximize screen time.",
        "Trong nền kinh tế sự chú ý, các ứng dụng được thiết kế với tính năng cuộn vô tận để tối đa hóa thời gian nhìn màn hình.",
        ["ielts", "future-of-work"]
    ),
    make_card(
        "digital detox", "/ˈdɪdʒɪtl ˈdiːtɑːks/",
        "(cụm danh từ) giai đoạn thanh lọc số (tạm ngưng sử dụng thiết bị điện tử để giải tỏa căng thẳng)",
        "Mental health counselors often recommend a weekend digital detox to restore focus and sleep quality.",
        "Các chuyên gia tư vấn sức khỏe tinh thần thường khuyên nên thực hiện thanh lọc số vào cuối tuần để phục hồi sự tập trung và giấc ngủ.",
        ["ielts", "future-of-work"]
    ),
    make_card(
        "crowdsourcing", "/ˈkraʊdsɔːrsɪŋ/",
        "(danh từ) huy động trí tuệ hoặc nguồn lực từ cộng đồng trực tuyến",
        "Astronomers used crowdsourcing to classify millions of galaxy images captured by space telescopes.",
        "Các nhà thiên văn học đã sử dụng phương pháp huy động cộng đồng để phân loại hàng triệu bức ảnh thiên hà chụp bởi kính viễn vọng không gian.",
        ["ielts", "future-of-work"]
    ),
    make_card(
        "open-source", "/ˌoʊpən ˈsɔːrs/",
        "(tính từ) mã nguồn mở (cho phép cộng đồng tự do xem, sửa đổi và phân phối)",
        "Collaborative open-source software powers much of the world's internet infrastructure.",
        "Phần mềm mã nguồn mở mang tính cộng tác đang vận hành phần lớn cơ sở hạ tầng Internet của thế giới.",
        ["ielts", "future-of-work"]
    ),
    make_card(
        "cognitive load", "/ˈkɑːɡnətɪv loʊd/",
        "(cụm danh từ) tải nhận thức (lượng thông tin mà bộ nhớ làm việc phải xử lý cùng lúc)",
        "Constant notifications from multiple work channels impose an overwhelming cognitive load on staff.",
        "Thông báo liên tục từ nhiều kênh công việc gây ra gánh nặng tải nhận thức quá mức lên nhân viên.",
        ["ielts", "future-of-work"]
    ),
    make_card(
        "asynchronous communication", "/eɪˈsɪŋkrənəs kəˌmjuːnɪˈkeɪʃn/",
        "(cụm danh từ) giao tiếp không đồng bộ (không đòi hỏi các bên phải phản hồi ngay lập tức cùng thời điểm)",
        "Global remote teams rely on asynchronous communication across different time zones.",
        "Các nhóm làm việc từ xa toàn cầu dựa vào giao tiếp không đồng bộ qua nhiều múi giờ khác nhau.",
        ["ielts", "future-of-work"]
    ),
    make_card(
        "techno-optimism", "/ˌteknoʊ ˈɑːptɪmɪzəm/",
        "(danh từ) niềm lạc quan công nghệ (tin rằng công nghệ sẽ giải quyết được mọi vấn đề nhân loại)",
        "Blind techno-optimism must be tempered with ethical regulations and environmental responsibility.",
        "Sự lạc quan công nghệ mù quáng cần được tiết chế bằng các quy định đạo đức và trách nhiệm môi trường.",
        ["ielts", "future-of-work"]
    ),
]


# ==============================================================================
# DECK 3: IELTS HEALTH, PSYCHOLOGY & PUBLIC HEALTH (90 cards)
# ==============================================================================
DECK_03_CARDS = [
    # Subtopic 1: Dịch tễ học & Phòng ngừa bệnh tật (23 cards)
    make_card(
        "epidemiological", "/ˌepɪˌdiːmiəˈlɑːdʒɪkl/",
        "(tính từ) thuộc về dịch tễ học",
        "Large-scale epidemiological studies revealed a strong link between air pollution and asthma.",
        "Các nghiên cứu dịch tễ học quy mô lớn đã chỉ ra mối liên hệ chặt chẽ giữa ô nhiễm không khí và bệnh hen suyễn.",
        ["ielts", "health", "medicine"]
    ),
    make_card(
        "pathogen", "/ˈpæθədʒən/",
        "(danh từ) mầm bệnh, tác nhân gây bệnh (vi rút, vi khuẩn, nấm)",
        "Water treatment plants filter out harmful waterborne pathogens before distribution.",
        "Các nhà máy xử lý nước lọc bỏ các mầm bệnh nguy hiểm lây qua đường nước trước khi phân phối.",
        ["ielts", "health", "medicine"]
    ),
    make_card(
        "contagious", "/kənˈteɪdʒəs/",
        "(tính từ) có tính lây nhiễm cao qua tiếp xúc trực tiếp hoặc gián tiếp",
        "Measles is one of the most contagious viral diseases known to medicine.",
        "Sởi là một trong những căn bệnh do vi rút có tính lây nhiễm cao nhất mà y học từng biết đến.",
        ["ielts", "health", "medicine"]
    ),
    make_card(
        "herd immunity", "/ˌhɜːrd ɪˈmjuːnəti/",
        "(cụm danh từ) miễn dịch cộng đồng",
        "High vaccination coverage is required to achieve herd immunity and protect vulnerable infants.",
        "Tỷ lệ bao phủ vắc-xin cao là điều cần thiết để đạt được miễn dịch cộng đồng và bảo vệ trẻ sơ sinh dễ bị tổn thương.",
        ["ielts", "health", "medicine"]
    ),
    make_card(
        "inoculation", "/ɪˌnɑːkjuˈleɪʃn/",
        "(danh từ) sự tiêm chủng, cấy mầm bệnh làm yếu để tạo miễn dịch",
        "Mass inoculation campaigns successfully eliminated smallpox across the globe.",
        "Các chiến dịch tiêm chủng hàng loạt đã xóa sổ thành công bệnh đậu mùa trên toàn cầu.",
        ["ielts", "health", "medicine"]
    ),
    make_card(
        "prophylactic", "/ˌproʊfəˈlæktɪk/",
        "(tính từ/danh từ) có tác dụng phòng bệnh; thuốc hoặc biện pháp dự phòng",
        "Travelers to tropical regions are often advised to take prophylactic antimalarial medication.",
        "Du khách đến các vùng nhiệt đới thường được khuyên uống thuốc dự phòng sốt rét.",
        ["ielts", "health", "medicine"]
    ),
    make_card(
        "quarantine", "/ˈkwɔːrəntiːn/",
        "(danh từ/động từ) sự cách ly kiểm dịch; cách ly y tế",
        "Imported livestock must undergo a strict thirty-day quarantine to prevent disease outbreaks.",
        "Gia súc nhập khẩu phải trải qua đợt cách ly kiểm dịch nghiêm ngặt kéo dài ba mươi ngày để ngăn dịch bệnh bùng phát.",
        ["ielts", "health", "medicine"]
    ),
    make_card(
        "vector-borne", "/ˈvektər bɔːrn/",
        "(tính từ) lây truyền qua vật chủ trung gian (như muỗi, ve, bọ chét)",
        "Rising global temperatures have expanded the geographic range of vector-borne illnesses like dengue.",
        "Nhiệt độ toàn cầu tăng lên đã mở rộng phạm vi địa lý của các bệnh lây truyền qua vật trung gian như sốt xuất huyết.",
        ["ielts", "health", "medicine"]
    ),
    make_card(
        "zoonotic", "/ˌzoʊəˈnɑːtɪk/",
        "(tính từ) lây truyền từ động vật sang người",
        "Deforestation increases human contact with wildlife, heightening the risk of zoonotic spillover.",
        "Nạn phá rừng làm tăng sự tiếp xúc giữa người và động vật hoang dã, làm gia tăng nguy cơ lây truyền bệnh từ động vật sang người.",
        ["ielts", "health", "medicine"]
    ),
    make_card(
        "antimicrobial resistance", "/ˌæntimaɪˈkroʊbiəl rɪˈzɪstəns/",
        "(cụm danh từ) tình trạng kháng thuốc kháng sinh / kháng vi sinh vật",
        "Overprescribing antibiotics in clinics and livestock farming accelerates antimicrobial resistance.",
        "Việc kê đơn thuốc kháng sinh quá mức tại phòng khám và trong chăn nuôi làm đẩy nhanh tình trạng kháng thuốc.",
        ["ielts", "health", "medicine"]
    ),
    make_card(
        "incubation period", "/ˌɪŋkjuˈbeɪʃn ˈpɪriəd/",
        "(cụm danh từ) thời gian ủ bệnh (từ khi nhiễm mầm bệnh đến khi phát triệu chứng)",
        "Because the virus has a long incubation period, infected travelers may pass thermal screenings.",
        "Vì vi rút có thời gian ủ bệnh dài, hành khách nhiễm bệnh có thể vượt qua khâu kiểm tra thân nhiệt.",
        ["ielts", "health", "medicine"]
    ),
    make_card(
        "asymptomatic", "/ˌeɪsɪmptəˈmætɪk/",
        "(tính từ) không có triệu chứng lâm sàng dù đã mang mầm bệnh",
        "Asymptomatic carriers can unknowingly transmit the infection to elderly family members.",
        "Người lành mang trùng không triệu chứng có thể vô tình truyền bệnh cho người cao tuổi trong gia đình.",
        ["ielts", "health", "medicine"]
    ),
    make_card(
        "virulence", "/ˈvɪrələns/",
        "(danh từ) độc lực, mức độ nguy hiểm và khả năng gây bệnh của vi sinh vật",
        "Genetic mutations can alter both the transmissibility and the virulence of a respiratory virus.",
        "Đột biến gen có thể làm thay đổi cả khả năng lây truyền lẫn độc lực của một loại vi rút đường hô hấp.",
        ["ielts", "health", "medicine"]
    ),
    make_card(
        "eradication", "/ɪˌrædɪˈkeɪʃn/",
        "(danh từ) sự xóa sổ hoàn toàn một dịch bệnh",
        "Clean water initiatives are central to the global eradication of guinea worm disease.",
        "Các sáng kiến nước sạch đóng vai trò trọng tâm trong việc xóa sổ hoàn toàn bệnh giun chỉ Guinea trên toàn cầu.",
        ["ielts", "health", "medicine"]
    ),
    make_card(
        "endemic", "/enˈdemɪk/",
        "(tính từ) lưu hành đặc hữu tại một khu vực hoặc quần thể nhất định",
        "Malaria remains endemic in several equatorial regions despite decades of mosquito control.",
        "Bệnh sốt rét vẫn lưu hành đặc hữu tại một số vùng xích đạo bất chấp hàng thập kỷ kiểm soát muỗi.",
        ["ielts", "health", "medicine"]
    ),
    make_card(
        "pandemic", "/pænˈdemɪk/",
        "(danh từ/tính từ) đại dịch toàn cầu",
        "The pandemic exposed critical vulnerabilities in international medical supply chains.",
        "Đại dịch đã phơi bày những điểm yếu nghiêm trọng trong chuỗi cung ứng vật tư y tế quốc tế.",
        ["ielts", "health", "medicine"]
    ),
    make_card(
        "immunization", "/ˌɪmjənəˈzeɪʃn/",
        "(danh từ) sự gây miễn dịch, chương trình tiêm chủng",
        "Routine childhood immunization saves millions of lives every year.",
        "Chương trình tiêm chủng định kỳ cho trẻ em cứu sống hàng triệu sinh mạng mỗi năm.",
        ["ielts", "health", "medicine"]
    ),
    make_card(
        "morbidity", "/mɔːrˈbɪdəti/",
        "(danh từ) tỷ lệ mắc bệnh, tình trạng bệnh tật trong quần thể",
        "Maternal morbidity has declined sharply thanks to improved prenatal screening.",
        "Tỷ lệ mắc bệnh ở bà mẹ mang thai đã giảm mạnh nhờ hoạt động sàng lọc trước sinh được cải thiện.",
        ["ielts", "health", "medicine"]
    ),
    make_card(
        "mortality rate", "/mɔːrˈtæləti reɪt/",
        "(cụm danh từ) tỷ lệ tử vong",
        "Access to neonatal intensive care has drastically lowered the infant mortality rate.",
        "Khả năng tiếp cận chăm sóc tích cực sơ sinh đã làm giảm đáng kể tỷ lệ tử vong ở trẻ sơ sinh.",
        ["ielts", "health", "medicine"]
    ),
    make_card(
        "contact tracing", "/ˈkɑːntækt ˈtreɪsɪŋ/",
        "(cụm danh từ) truy vết tiếp xúc dịch tễ",
        "Thorough contact tracing helped public health officials contain the localized outbreak.",
        "Hoạt động truy vết tiếp xúc kỹ lưỡng đã giúp giới chức y tế công cộng khoanh vùng được ổ dịch cục bộ.",
        ["ielts", "health", "medicine"]
    ),
    make_card(
        "clinical trial", "/ˈklɪnɪkl ˈtraɪəl/",
        "(cụm danh từ) thử nghiệm lâm sàng (trên người để kiểm tra độ an toàn và hiệu quả của thuốc)",
        "Every new vaccine must pass rigorous three-phase clinical trials before regulatory approval.",
        "Mỗi loại vắc-xin mới đều phải vượt qua các thử nghiệm lâm sàng ba giai đoạn khắt khe trước khi được cấp phép.",
        ["ielts", "health", "medicine"]
    ),
    make_card(
        "placebo effect", "/pləˈsiːboʊ ɪˈfekt/",
        "(cụm danh từ) hiệu ứng giả dược (bệnh nhân thuyên giảm nhờ niềm tin vào phương pháp điều trị)",
        "Double-blind studies are designed to separate genuine drug efficacy from the placebo effect.",
        "Các nghiên cứu mù đôi được thiết kế để tách biệt hiệu quả thực sự của thuốc với hiệu ứng giả dược.",
        ["ielts", "health", "medicine"]
    ),
    make_card(
        "prognosis", "/prɑːɡˈnoʊsɪs/",
        "(danh từ) tiên lượng bệnh (dự đoán diễn tiến và khả năng hồi phục của bệnh nhân)",
        "Early detection of localized tumors greatly improves a patient's long-term prognosis.",
        "Phát hiện sớm các khối u khu trú giúp cải thiện đáng kể tiên lượng lâu dài của bệnh nhân.",
        ["ielts", "health", "medicine"]
    ),

    # Subtopic 2: Sức khỏe tinh thần & Tâm lý trị liệu (23 cards)
    make_card(
        "psychotherapy", "/ˌsaɪkoʊˈθerəpi/",
        "(danh từ) tâm lý trị liệu",
        "Combining medication with regular psychotherapy often yields the best outcomes for severe depression.",
        "Kết hợp dùng thuốc với tâm lý trị liệu định kỳ thường mang lại kết quả tốt nhất cho chứng trầm cảm nặng.",
        ["ielts", "psychology", "health"]
    ),
    make_card(
        "cognitive behavioral therapy", "/ˈkɑːɡnətɪv bɪˈheɪvjərəl ˈθerəpi/",
        "(cụm danh từ) liệu pháp nhận thức - hành vi (CBT)",
        "Cognitive behavioral therapy helps patients identify and reframe negative thought patterns.",
        "Liệu pháp nhận thức - hành vi giúp bệnh nhân nhận diện và điều chỉnh các khuôn mẫu suy nghĩ tiêu cực.",
        ["ielts", "psychology", "health"]
    ),
    make_card(
        "burnout", "/ˈbɜːrnaʊt/",
        "(danh từ) hội chứng kiệt sức nghề nghiệp do căng thẳng kéo dài",
        "Excessive overtime and lack of autonomy are primary drivers of healthcare worker burnout.",
        "Làm thêm giờ quá mức và thiếu quyền tự chủ là những nguyên nhân chính dẫn đến kiệt sức ở nhân viên y tế.",
        ["ielts", "psychology", "health"]
    ),
    make_card(
        "chronic stress", "/ˈkrɑːnɪk stres/",
        "(cụm danh từ) căng thẳng mạn tính kéo dài",
        "Prolonged exposure to chronic stress elevates cortisol levels and weakens immune function.",
        "Tiếp xúc kéo dài với căng thẳng mạn tính làm tăng nồng độ cortisol và suy yếu chức năng miễn dịch.",
        ["ielts", "psychology", "health"]
    ),
    make_card(
        "anxiety disorder", "/æŋˈzaɪəti dɪsˈɔːrdər/",
        "(cụm danh từ) rối loạn lo âu",
        "Generalized anxiety disorder is characterized by persistent, uncontrollable worry about everyday matters.",
        "Rối loạn lo âu lan tỏa đặc trưng bởi sự lo lắng dai dẳng, khó kiểm soát về những vấn đề thường ngày.",
        ["ielts", "psychology", "health"]
    ),
    make_card(
        "post-traumatic stress", "/ˌpoʊst trəˈmætɪk stres/",
        "(cụm danh từ) căng thẳng sau sang chấn (PTSD)",
        "Emergency responders receive specialized counseling to process post-traumatic stress.",
        "Lực lượng cứu hộ khẩn cấp được tư vấn tâm lý chuyên biệt để vượt qua căng thẳng sau sang chấn.",
        ["ielts", "psychology", "health"]
    ),
    make_card(
        "mindfulness", "/ˈmaɪndflnəs/",
        "(danh từ) chánh niệm, sự thực hành tập trung tâm trí vào hiện tại",
        "Practicing daily mindfulness meditation has been shown to reduce emotional reactivity.",
        "Thực hành thiền chánh niệm hàng ngày đã được chứng minh giúp giảm phản ứng cảm xúc bốc đồng.",
        ["ielts", "psychology", "health"]
    ),
    make_card(
        "neurotransmitter", "/ˌnʊroʊtrænzˈmɪtər/",
        "(danh từ) chất dẫn truyền thần kinh",
        "Chemical imbalances in key neurotransmitters can affect mood, sleep, and appetite.",
        "Sự mất cân bằng hóa học ở các chất dẫn truyền thần kinh chủ chốt có thể ảnh hưởng đến tâm trạng, giấc ngủ và sự thèm ăn.",
        ["ielts", "psychology", "health"]
    ),
    make_card(
        "serotonin", "/ˌserəˈtoʊnɪn/",
        "(danh từ) serotonin (chất dẫn truyền thần kinh điều hòa tâm trạng và giấc ngủ)",
        "Exposure to natural morning sunlight helps regulate serotonin production in the brain.",
        "Tiếp xúc với ánh nắng tự nhiên buổi sáng giúp điều hòa quá trình sản sinh serotonin trong não bộ.",
        ["ielts", "psychology", "health"]
    ),
    make_card(
        "dopamine", "/ˈdoʊpəmiːn/",
        "(danh từ) dopamine (hormone/chất dẫn truyền thần kinh tạo cảm giác hưng phấn và động lực)",
        "Social media notifications trigger rapid dopamine spikes that reinforce compulsive checking.",
        "Thông báo mạng xã hội kích hoạt các đợt tăng vọt dopamine nhanh chóng, củng cố thói quen kiểm tra điện thoại liên tục.",
        ["ielts", "psychology", "health"]
    ),
    make_card(
        "psychosomatic", "/ˌsaɪkoʊsoʊˈmætɪk/",
        "(tính từ) tâm thể (triệu chứng bệnh lý cơ thể bắt nguồn từ hoặc trầm trọng hơn do yếu tố tâm lý)",
        "Severe emotional distress can manifest as psychosomatic symptoms such as tension headaches.",
        "Sự đau khổ cảm xúc nghiêm trọng có thể biểu hiện thành các triệu chứng tâm thể như đau đầu do căng thẳng.",
        ["ielts", "psychology", "health"]
    ),
    make_card(
        "stigmatization", "/ˌstɪɡmətəˈzeɪʃn/",
        "(danh từ) sự kỳ thị, định kiến xã hội (đối với người mắc bệnh tâm lý hoặc truyền nhiễm)",
        "Public awareness campaigns aim to reduce the social stigmatization of mental illness.",
        "Các chiến dịch nâng cao nhận thức cộng đồng hướng tới việc xóa bỏ sự kỳ thị xã hội đối với bệnh tâm lý.",
        ["ielts", "psychology", "health"]
    ),
    make_card(
        "emotional regulation", "/ɪˈmoʊʃənl ˌreɡjuˈleɪʃn/",
        "(cụm danh từ) khả năng điều hòa, làm chủ cảm xúc",
        "Early childhood education plays a vital role in teaching healthy emotional regulation.",
        "Giáo dục mầm non đóng vai trò quan trọng trong việc dạy trẻ kỹ năng điều hòa cảm xúc lành mạnh.",
        ["ielts", "psychology", "health"]
    ),
    make_card(
        "coping mechanism", "/ˈkoʊpɪŋ ˈmekənɪzəm/",
        "(cụm danh từ) cơ chế đối phó, cách thức vượt qua nghịch cảnh và áp lực tâm lý",
        "Journaling and physical exercise serve as constructive coping mechanisms during grief.",
        "Viết nhật ký và tập thể dục đóng vai trò là những cơ chế đối phó tích cực trong giai đoạn đau buồn.",
        ["ielts", "psychology", "health"]
    ),
    make_card(
        "insomnia", "/ɪnˈsɑːmniə/",
        "(danh từ) chứng mất ngủ",
        "Blue light emitted by smartphone screens can disrupt melatonin secretion and cause insomnia.",
        "Ánh sáng xanh phát ra từ màn hình điện thoại thông minh có thể làm rối loạn tiết melatonin và gây mất ngủ.",
        ["ielts", "psychology", "health"]
    ),
    make_card(
        "circadian rhythm", "/sɜːrˈkeɪdiən ˈrɪðəm/",
        "(cụm danh từ) nhịp sinh học ngày đêm (chu kỳ 24 giờ của cơ thể)",
        "Rotating night shifts frequently desynchronize a worker's natural circadian rhythm.",
        "Ca làm việc đêm luân phiên thường xuyên làm lệch pha nhịp sinh học tự nhiên của người lao động.",
        ["ielts", "psychology", "health"]
    ),
    make_card(
        "depressive episode", "/dɪˈpresɪv ˈepɪsoʊd/",
        "(cụm danh từ) giai đoạn trầm cảm",
        "Early intervention from family and clinicians can shorten the duration of a depressive episode.",
        "Sự can thiệp sớm từ gia đình và bác sĩ lâm sàng có thể rút ngắn thời gian kéo dài của một giai đoạn trầm cảm.",
        ["ielts", "psychology", "health"]
    ),
    make_card(
        "psychiatric", "/ˌsaɪkiˈætrɪk/",
        "(tính từ) thuộc về tâm thần học",
        "Integrating psychiatric services into community clinics makes mental healthcare more accessible.",
        "Tích hợp dịch vụ tâm thần học vào các phòng khám cộng đồng giúp việc chăm sóc sức khỏe tinh thần dễ tiếp cận hơn.",
        ["ielts", "psychology", "health"]
    ),
    make_card(
        "compulsive behavior", "/kəmˈpʌlsɪv bɪˈheɪvjər/",
        "(cụm danh từ) hành vi cưỡng chế, thôi thúc lặp đi lặp lại khó kiểm soát",
        "Therapists investigate the underlying triggers that drive a patient's compulsive behavior.",
        "Các nhà trị liệu tìm hiểu những tác nhân sâu xa thúc đẩy hành vi cưỡng chế của bệnh nhân.",
        ["ielts", "psychology", "health"]
    ),
    make_card(
        "panic attack", "/ˈpænɪk əˈtæk/",
        "(cụm danh từ) cơn hoảng loạn cấp tính",
        "Controlled deep breathing can help calm the nervous system during a sudden panic attack.",
        "Hít thở sâu có kiểm soát có thể giúp làm dịu hệ thần kinh trong cơn hoảng loạn đột ngột.",
        ["ielts", "psychology", "health"]
    ),
    make_card(
        "neurodivergent", "/ˌnʊroʊdaɪˈvɜːrdʒənt/",
        "(tính từ) đa dạng thần kinh (có sự khác biệt tự nhiên trong hoạt động não bộ như tự kỷ, ADHD)",
        "Inclusive workplaces adapt sensory environments to support neurodivergent employees.",
        "Môi trường làm việc hòa nhập điều chỉnh không gian giác quan để hỗ trợ các nhân viên thuộc nhóm đa dạng thần kinh.",
        ["ielts", "psychology", "health"]
    ),
    make_card(
        "bereavement", "/bɪˈriːvmənt/",
        "(danh từ) nỗi đau mất người thân",
        "Support groups offer a compassionate space for individuals navigating bereavement.",
        "Các nhóm hỗ trợ mang lại không gian sẻ chia ấm áp cho những người đang trải qua nỗi đau mất người thân.",
        ["ielts", "psychology", "health"]
    ),
    make_card(
        "holistic well-being", "/hoʊˈlɪstɪk ˈwel biːɪŋ/",
        "(cụm danh từ) sức khỏe toàn diện (cả thể chất, tinh thần và xã hội)",
        "Modern healthcare increasingly recognizes that physical recovery is tied to holistic well-being.",
        "Y tế hiện đại ngày càng nhận thức rõ rằng sự hồi phục thể chất gắn liền với sức khỏe toàn diện.",
        ["ielts", "psychology", "health"]
    ),

    # Subtopic 3: Dinh dưỡng, Trao đổi chất & Lối sống (22 cards)
    make_card(
        "metabolism", "/məˈtæbəlɪzəm/",
        "(danh từ) quá trình trao đổi chất trong cơ thể",
        "Strength training builds lean muscle mass, which naturally boosts resting metabolism.",
        "Tập luyện sức mạnh giúp xây dựng khối cơ nạc, qua đó thúc đẩy tự nhiên quá trình trao đổi chất khi nghỉ ngơi.",
        ["ielts", "health", "nutrition"]
    ),
    make_card(
        "cardiovascular", "/ˌkɑːrdioʊˈvæskjələr/",
        "(tính từ) thuộc về hệ tim mạch",
        "Brisk walking for thirty minutes a day significantly lowers the risk of cardiovascular disease.",
        "Đi bộ nhanh ba mươi phút mỗi ngày làm giảm đáng kể nguy cơ mắc bệnh tim mạch.",
        ["ielts", "health", "nutrition"]
    ),
    make_card(
        "obesity", "/oʊˈbiːsəti/",
        "(danh từ) tình trạng béo phì",
        "Taxing sugary beverages is one policy measure aimed at curbing childhood obesity.",
        "Đánh thuế đồ uống có đường là một biện pháp chính sách nhằm kiềm chế tình trạng béo phì ở trẻ em.",
        ["ielts", "health", "nutrition"]
    ),
    make_card(
        "malnutrition", "/ˌmælnuˈtrɪʃn/",
        "(danh từ) tình trạng suy dinh dưỡng hoặc mất cân bằng dinh dưỡng",
        "Fortifying staple grains with iron and folic acid helps combat hidden malnutrition.",
        "Bổ sung sắt và axit folic vào ngũ cốc thiết yếu giúp chống lại tình trạng thiếu hụt vi chất dinh dưỡng tiềm ẩn.",
        ["ielts", "health", "nutrition"]
    ),
    make_card(
        "micronutrient", "/ˈmaɪkroʊˌnuːtriənt/",
        "(danh từ) vi chất dinh dưỡng (vitamin và khoáng chất cần thiết với lượng nhỏ)",
        "A diet rich in colorful vegetables ensures an adequate supply of essential micronutrients.",
        "Chế độ ăn giàu rau củ nhiều màu sắc đảm bảo cung cấp đủ các vi chất dinh dưỡng thiết yếu.",
        ["ielts", "health", "nutrition"]
    ),
    make_card(
        "macronutrient", "/ˈmækroʊˌnuːtriənt/",
        "(danh từ) chất dinh dưỡng đa lượng (chất đạm, chất béo, tinh bột)",
        "Endurance athletes carefully balance their macronutrient ratios before a marathon.",
        "Các vận động viên sức bền cân đối kỹ lưỡng tỷ lệ các chất dinh dưỡng đa lượng trước cuộc thi marathon.",
        ["ielts", "health", "nutrition"]
    ),
    make_card(
        "antioxidant", "/ˌæntiˈɑːksɪdənt/",
        "(danh từ) chất chống oxy hóa (bảo vệ tế bào khỏi gốc tự do)",
        "Berries and green tea contain potent antioxidants that help reduce cellular inflammation.",
        "Các loại quả mọng và trà xanh chứa chất chống oxy hóa mạnh giúp giảm viêm ở cấp độ tế bào.",
        ["ielts", "health", "nutrition"]
    ),
    make_card(
        "glycemic index", "/ɡlaɪˈsiːmɪk ˈɪndeks/",
        "(cụm danh từ) chỉ số đường huyết của thực phẩm (tốc độ làm tăng đường máu sau ăn)",
        "Whole grains have a lower glycemic index than refined white bread, providing steadier energy.",
        "Ngũ cốc nguyên hạt có chỉ số đường huyết thấp hơn bánh mì trắng tinh chế, cung cấp nguồn năng lượng ổn định hơn.",
        ["ielts", "health", "nutrition"]
    ),
    make_card(
        "cholesterol", "/kəˈlestərɔːl/",
        "(danh từ) mỡ máu, cholesterol",
        "Replacing trans fats with unsaturated plant oils helps maintain healthy cholesterol levels.",
        "Thay thế chất béo chuyển hóa bằng dầu thực vật không bão hòa giúp duy trì mức cholesterol lành mạnh.",
        ["ielts", "health", "nutrition"]
    ),
    make_card(
        "hypertension", "/ˌhaɪpərˈtenʃn/",
        "(danh từ) bệnh cao huyết áp, tăng huyết áp",
        "Reducing dietary sodium intake is a primary recommendation for managing hypertension.",
        "Giảm lượng muối natri trong khẩu phần ăn là khuyến nghị hàng đầu để kiểm soát bệnh tăng huyết áp.",
        ["ielts", "health", "nutrition"]
    ),
    make_card(
        "type 2 diabetes", "/ˌtaɪp ˈtuː ˌdaɪəˈbiːtiːz/",
        "(cụm danh từ) bệnh tiểu đường (đái tháo đường) tuýp 2",
        "Regular physical activity improves insulin sensitivity and helps prevent type 2 diabetes.",
        "Hoạt động thể chất đều đặn giúp cải thiện độ nhạy insulin và ngăn ngừa bệnh tiểu đường tuýp 2.",
        ["ielts", "health", "nutrition"]
    ),
    make_card(
        "ultra-processed food", "/ˌʌltrə ˈprɑːsest fuːd/",
        "(cụm danh từ) thực phẩm siêu chế biến (chứa nhiều phụ gia, đường, muối và chất bảo quản)",
        "High consumption of ultra-processed food is correlated with metabolic disorders.",
        "Tiêu thụ nhiều thực phẩm siêu chế biến có tương quan mật thiết với các chứng rối loạn chuyển hóa.",
        ["ielts", "health", "nutrition"]
    ),
    make_card(
        "caloric intake", "/kəˈlɔːrɪk ˈɪnteɪk/",
        "(cụm danh từ) lượng calo nạp vào cơ thể",
        "Clear nutritional labeling helps consumers monitor their daily caloric intake.",
        "Nhãn dinh dưỡng rõ ràng giúp người tiêu dùng theo dõi lượng calo nạp vào hàng ngày.",
        ["ielts", "health", "nutrition"]
    ),
    make_card(
        "intermittent fasting", "/ˌɪntərˈmɪtənt ˈfæstɪŋ/",
        "(cụm danh từ) chế độ nhịn ăn gián đoạn",
        "Clinical researchers are investigating the effects of intermittent fasting on cellular repair.",
        "Các nhà nghiên cứu lâm sàng đang tìm hiểu tác động của chế độ nhịn ăn gián đoạn đối với sự phục hồi tế bào.",
        ["ielts", "health", "nutrition"]
    ),
    make_card(
        "gut microbiome", "/ɡʌt ˌmaɪkroʊˈbaɪoʊm/",
        "(cụm danh từ) hệ vi sinh vật đường ruột",
        "Fermented foods and dietary fiber nourish a diverse and resilient gut microbiome.",
        "Thực phẩm lên men và chất xơ nuôi dưỡng một hệ vi sinh vật đường ruột đa dạng và khỏe mạnh.",
        ["ielts", "health", "nutrition"]
    ),
    make_card(
        "osteoporosis", "/ˌɑːstioʊpəˈroʊsɪs/",
        "(danh từ) bệnh loãng xương",
        "Adequate calcium and vitamin D intake throughout adulthood helps ward off osteoporosis.",
        "Bổ sung đủ canxi và vitamin D trong suốt tuổi trưởng thành giúp ngăn ngừa bệnh loãng xương.",
        ["ielts", "health", "nutrition"]
    ),
    make_card(
        "longevity", "/lɔːnˈdʒevəti/",
        "(danh từ) tuổi thọ cao, sự trường thọ",
        "Strong social ties and a plant-rich diet are common traits in regions known for human longevity.",
        "Gắn kết xã hội bền chặt và chế độ ăn giàu thực vật là đặc điểm chung ở những vùng nổi tiếng về sự trường thọ.",
        ["ielts", "health", "nutrition"]
    ),
    make_card(
        "life expectancy", "/ˈlaɪf ɪkspektənsi/",
        "(cụm danh từ) tuổi thọ trung bình kỳ vọng của dân số",
        "Advances in sanitation and antibiotics doubled global life expectancy over the past century.",
        "Những tiến bộ về vệ sinh dịch tễ và thuốc kháng sinh đã nhân đôi tuổi thọ trung bình toàn cầu trong thế kỷ qua.",
        ["ielts", "health", "nutrition"]
    ),
    make_card(
        "dehydration", "/ˌdiːhaɪˈdreɪʃn/",
        "(danh từ) tình trạng mất nước của cơ thể",
        "Elderly individuals are particularly susceptible to severe dehydration during summer heatwaves.",
        "Người cao tuổi đặc biệt dễ bị mất nước nghiêm trọng trong các đợt nắng nóng mùa hè.",
        ["ielts", "health", "nutrition"]
    ),
    make_card(
        "electrolyte", "/ɪˈlektrəlaɪt/",
        "(danh từ) chất điện giải (như natri, kali, magie trong dịch cơ thể)",
        "Replenishing water and electrolytes is crucial after intense physical exertion in hot weather.",
        "Bù nước và chất điện giải là điều tối quan trọng sau khi vận động thể lực cường độ cao dưới thời tiết nóng bức.",
        ["ielts", "health", "nutrition"]
    ),
    make_card(
        "aerobic exercise", "/eˈroʊbɪk ˈeksərsaɪz/",
        "(cụm danh từ) bài tập thể dục nhịp điệu / vận động ưa khí (bơi lội, chạy bộ, đạp xe)",
        "Consistent aerobic exercise strengthens the heart muscle and improves lung capacity.",
        "Tập thể dục ưa khí đều đặn giúp củng cố cơ tim và cải thiện dung tích phổi.",
        ["ielts", "health", "nutrition"]
    ),
    make_card(
        "homeostasis", "/ˌhoʊmioʊˈsteɪsɪs/",
        "(danh từ) cân bằng nội môi (khả năng tự duy trì trạng thái ổn định bên trong cơ thể)",
        "Sweating and shivering are physiological mechanisms that maintain thermal homeostasis.",
        "Đổ mồ hôi và run rẩy là những cơ chế sinh lý giúp duy trì sự cân bằng nội môi về thân nhiệt.",
        ["ielts", "health", "nutrition"]
    ),

    # Subtopic 4: Hệ thống & Chính sách y tế công cộng (22 cards)
    make_card(
        "universal healthcare", "/ˌjuːnɪˈvɜːrsl ˈhelθker/",
        "(cụm danh từ) hệ thống chăm sóc y tế toàn dân",
        "Proponents of universal healthcare argue that medical treatment should never lead to bankruptcy.",
        "Những người ủng hộ y tế toàn dân lập luận rằng việc điều trị bệnh không bao giờ nên đẩy người dân vào cảnh phá sản.",
        ["ielts", "public-health"]
    ),
    make_card(
        "preventive medicine", "/prɪˈventɪv ˈmedɪsn/",
        "(cụm danh từ) y học dự phòng (tập trung phòng bệnh hơn chữa bệnh)",
        "Investing in preventive medicine reduces long-term spending on emergency hospital care.",
        "Đầu tư vào y học dự phòng giúp giảm chi tiêu dài hạn cho việc cấp cứu và điều trị tại bệnh viện.",
        ["ielts", "public-health"]
    ),
    make_card(
        "palliative care", "/ˈpæliətɪv ker/",
        "(cụm danh từ) chăm sóc giảm nhẹ (giảm đau và nâng cao chất lượng sống cho bệnh nhân nặng)",
        "Compassionate palliative care focuses on relieving pain and supporting patients' families.",
        "Chăm sóc giảm nhẹ giàu tính nhân văn tập trung vào việc xoa dịu cơn đau và nâng đỡ tinh thần gia đình bệnh nhân.",
        ["ielts", "public-health"]
    ),
    make_card(
        "telemedicine", "/ˈtelɪmedɪsn/",
        "(danh từ) y tế từ xa (khám và tư vấn bệnh qua nền tảng viễn thông)",
        "Telemedicine consultations allow rural patients to consult specialists without traveling for hours.",
        "Các buổi khám y tế từ xa cho phép bệnh nhân vùng nông thôn tham vấn bác sĩ chuyên khoa mà không phải di chuyển hàng giờ.",
        ["ielts", "public-health"]
    ),
    make_card(
        "triage", "/triˈɑːʒ/",
        "(danh từ/động từ) sự phân loại mức độ ưu tiên cấp cứu bệnh nhân",
        "Emergency room nurses perform rapid triage to ensure critically injured patients are treated first.",
        "Các điều dưỡng phòng cấp cứu thực hiện phân loại nhanh để đảm bảo bệnh nhân chấn thương nguy kịch được cứu chữa trước.",
        ["ielts", "public-health"]
    ),
    make_card(
        "outpatient clinic", "/ˈaʊtpeɪʃnt ˈklɪnɪk/",
        "(cụm danh từ) phòng khám ngoại trú (bệnh nhân khám và điều trị trong ngày, không nằm viện qua đêm)",
        "Minor surgical procedures are increasingly performed at an outpatient clinic.",
        "Các thủ thuật tiểu phẫu ngày càng được thực hiện nhiều tại phòng khám ngoại trú.",
        ["ielts", "public-health"]
    ),
    make_card(
        "inpatient care", "/ˈɪnpeɪʃnt ker/",
        "(cụm danh từ) điều trị nội trú (bệnh nhân nhập viện và lưu lại theo dõi)",
        "Complex post-operative recovery requires round-the-clock inpatient care.",
        "Quá trình hồi phục phức tạp sau phẫu thuật đòi hỏi sự chăm sóc nội trú liên tục suốt ngày đêm.",
        ["ielts", "public-health"]
    ),
    make_card(
        "primary care", "/ˈpraɪmeri ker/",
        "(cụm danh từ) chăm sóc sức khỏe ban đầu, y tế tuyến cơ sở",
        "Strengthening community primary care prevents hospital emergency wards from becoming overcrowded.",
        "Củng cố mạng lưới y tế tuyến cơ sở giúp ngăn tình trạng quá tải tại các khoa cấp cứu bệnh viện.",
        ["ielts", "public-health"]
    ),
    make_card(
        "geriatrics", "/ˌdʒeriˈætrɪks/",
        "(danh từ) lão khoa (chuyên ngành y học chăm sóc sức khỏe người cao tuổi)",
        "As the global population ages, medical schools are expanding their training in geriatrics.",
        "Khi dân số toàn cầu già hóa, các trường y đang mở rộng chương trình đào tạo chuyên ngành lão khoa.",
        ["ielts", "public-health"]
    ),
    make_card(
        "pediatrics", "/ˌpiːdiˈætrɪks/",
        "(danh từ) nhi khoa (chuyên ngành y học chăm sóc sức khỏe trẻ em)",
        "After graduating from medical school, she completed a three-year residency in pediatrics.",
        "Sau khi tốt nghiệp trường y, cô ấy đã hoàn thành ba năm bác sĩ nội trú chuyên ngành nhi khoa.",
        ["ielts", "public-health"]
    ),
    make_card(
        "oncology", "/ɑːŋˈkɑːlədʒi/",
        "(danh từ) ung bướu học (chuyên ngành nghiên cứu và điều trị ung thư)",
        "Breakthrough immunotherapies have transformed treatment protocols in modern oncology.",
        "Các liệu pháp miễn dịch đột phá đã làm thay đổi phác đồ điều trị trong ngành ung bướu học hiện đại.",
        ["ielts", "public-health"]
    ),
    make_card(
        "diagnostics", "/ˌdaɪəɡˈnɑːstɪks/",
        "(danh từ) kỹ thuật và phương pháp chẩn đoán y khoa",
        "Rapid point-of-care diagnostics enable doctors to identify infections within minutes.",
        "Kỹ thuật chẩn đoán nhanh tại chỗ giúp bác sĩ xác định tình trạng nhiễm trùng chỉ trong vài phút.",
        ["ielts", "public-health"]
    ),
    make_card(
        "generic drug", "/dʒəˈnerɪk drʌɡ/",
        "(cụm danh từ) thuốc gốc, thuốc generic (có cùng hoạt chất với thuốc biệt dược nhưng giá rẻ hơn sau khi hết hạn bằng sáng chế)",
        "Approving affordable generic drugs substantially lowers healthcare costs for chronic patients.",
        "Cấp phép các loại thuốc generic giá phải chăng giúp giảm đáng kể chi phí y tế cho bệnh nhân mạn tính.",
        ["ielts", "public-health"]
    ),
    make_card(
        "health disparity", "/helθ dɪˈspærəti/",
        "(cụm danh từ) sự chênh lệch, bất bình đẳng về tiếp cận và chất lượng y tế",
        "Mobile medical units are deployed to narrow the health disparity between urban and remote areas.",
        "Các đội y tế lưu động được triển khai nhằm thu hẹp sự chênh lệch y tế giữa khu vực đô thị và vùng sâu vùng xa.",
        ["ielts", "public-health"]
    ),
    make_card(
        "public sanitation", "/ˈpʌblɪk ˌsænɪˈteɪʃn/",
        "(cụm danh từ) vệ sinh dịch tễ công cộng (hệ thống nước sạch, xử lý nước thải và rác thải)",
        "Modern sewage networks and public sanitation eradicated cholera from industrial cities.",
        "Mạng lưới thoát nước hiện đại và vệ sinh công cộng đã xóa sổ bệnh dịch tả khỏi các thành phố công nghiệp.",
        ["ielts", "public-health"]
    ),
    make_card(
        "maternal health", "/məˈtɜːrnl helθ/",
        "(cụm danh từ) sức khỏe bà mẹ (trong thai kỳ, khi sinh nở và sau sinh)",
        "Skilled birth attendants and prenatal nutrition programs are vital for maternal health.",
        "Đội ngũ hộ sinh lành nghề và các chương trình dinh dưỡng thai kỳ đóng vai trò sống còn đối với sức khỏe bà mẹ.",
        ["ielts", "public-health"]
    ),
    make_card(
        "immunodeficiency", "/ˌɪmjənoʊdɪˈfɪʃnsi/",
        "(danh từ) tình trạng suy giảm miễn dịch",
        "Patients with severe immunodeficiency must be protected from opportunistic hospital infections.",
        "Bệnh nhân bị suy giảm miễn dịch nặng cần được bảo vệ khỏi các bệnh nhiễm trùng cơ hội trong bệnh viện.",
        ["ielts", "public-health"]
    ),
    make_card(
        "autoimmune disease", "/ˌɔːtoʊɪˈmjuːn dɪˈziːz/",
        "(cụm danh từ) bệnh tự miễn (hệ miễn dịch tấn công nhầm vào các tế bào lành của cơ thể)",
        "Rheumatoid arthritis is an autoimmune disease that causes chronic inflammation of the joints.",
        "Viêm khớp dạng thấp là một bệnh tự miễn gây viêm mạn tính tại các khớp xương.",
        ["ielts", "public-health"]
    ),
    make_card(
        "comorbidity", "/ˌkoʊmɔːrˈbɪdəti/",
        "(danh từ) bệnh nền đồng mắc (sự hiện diện đồng thời của hai hay nhiều bệnh lý ở một bệnh nhân)",
        "Hypertension and diabetes are common comorbidities that complicate surgical recovery.",
        "Tăng huyết áp và tiểu đường là những bệnh lý đồng mắc phổ biến làm phức tạp quá trình hồi phục sau phẫu thuật.",
        ["ielts", "public-health"]
    ),
    make_card(
        "sedation", "/sɪˈdeɪʃn/",
        "(danh từ) sự gây mê nhẹ hoặc dùng thuốc an thần trong y khoa",
        "The endoscopic examination was performed under mild conscious sedation.",
        "Ca nội soi kiểm tra được thực hiện dưới tác dụng gây an thần nhẹ khi bệnh nhân vẫn tỉnh táo.",
        ["ielts", "public-health"]
    ),
    make_card(
        "remission", "/rɪˈmɪʃn/",
        "(danh từ) giai đoạn thuyên giảm bệnh (triệu chứng bệnh giảm mạnh hoặc biến mất tạm thời/hoàn toàn)",
        "Following six months of targeted therapy, the patient's lymphoma entered complete remission.",
        "Sau sáu tháng điều trị đích, căn bệnh ung thư hạch của bệnh nhân đã bước vào giai đoạn thuyên giảm hoàn toàn.",
        ["ielts", "public-health"]
    ),
    make_card(
        "convalescence", "/ˌkɑːnvəˈlesns/",
        "(danh từ) thời kỳ dưỡng bệnh, giai đoạn hồi phục sức khỏe sau cơn bạo bệnh hoặc phẫu thuật",
        "Adequate rest and physical therapy are essential during a patient's post-surgical convalescence.",
        "Nghỉ ngơi đầy đủ và vật lý trị liệu là điều thiết yếu trong thời kỳ dưỡng bệnh sau phẫu thuật của bệnh nhân.",
        ["ielts", "public-health"]
    ),
]


# ==============================================================================
# DECK 4: DIGITAL SAT VERBAL (100 cards)
# ==============================================================================
DECK_04_CARDS = [
    # Subtopic 1: Từ vựng ngữ cảnh sắc thái cao (Words in Context) (25 cards)
    make_card(
        "ubiquitous", "/juːˈbɪkwɪtəs/",
        "(tính từ) có mặt ở khắp mọi nơi, phổ biến rộng khắp",
        "Smartphones have become so ubiquitous that payphones have virtually vanished.",
        "Điện thoại thông minh đã trở nên phổ biến khắp mọi nơi đến mức bốt điện thoại công cộng gần như biến mất.",
        ["sat", "digital-sat", "verbal"]
    ),
    make_card(
        "ephemeral", "/ɪˈfemərəl/",
        "(tính từ) phù du, ngắn ngủi, sớm nở tối tàn",
        "Desert wildflowers enjoy only an ephemeral bloom after rare spring rainstorms.",
        "Hoa dại sa mạc chỉ nở rộ ngắn ngủi sau những cơn mưa rào mùa xuân hiếm hoi.",
        ["sat", "digital-sat", "verbal"]
    ),
    make_card(
        "pragmatic", "/præɡˈmætɪk/",
        "(tính từ) thực tế, thực dụng, chú trọng tính hiệu quả khả thi",
        "The city council adopted a pragmatic solution that balanced environmental goals with budget limits.",
        "Hội đồng thành phố đã thông qua một giải pháp thực tế giúp cân bằng mục tiêu môi trường với giới hạn ngân sách.",
        ["sat", "digital-sat", "verbal"]
    ),
    make_card(
        "ambivalent", "/æmˈbɪvələnt/",
        "(tính từ) có cảm xúc hoặc thái độ mâu thuẫn, vừa yêu vừa ghét, lưỡng lự",
        "Critics remained ambivalent about the film, praising its visuals while faulting its pacing.",
        "Giới phê bình vẫn giữ thái độ lưỡng lự về bộ phim, khen ngợi phần hình ảnh nhưng chê nhịp phim.",
        ["sat", "digital-sat", "verbal"]
    ),
    make_card(
        "esoteric", "/ˌesəˈterɪk/",
        "(tính từ) thâm sâu, bí truyền, chỉ một nhóm nhỏ có chuyên môn mới hiểu được",
        "The treatise on medieval alchemy is filled with esoteric symbols that baffle casual readers.",
        "Chuyên luận về giả kim thuật thời Trung cổ chứa đầy những ký hiệu thâm sâu làm bối rối độc giả phổ thông.",
        ["sat", "digital-sat", "verbal"]
    ),
    make_card(
        "ostentatious", "/ˌɑːstenˈteɪʃəs/",
        "(tính từ) phô trương, hào nhoáng nhằm gây sự chú ý",
        "Instead of an ostentatious mansion, the billionaire preferred a modest cabin by the lake.",
        "Thay vì một dinh thự phô trương, vị tỷ phú lại thích một căn nhà gỗ giản dị bên hồ.",
        ["sat", "digital-sat", "verbal"]
    ),
    make_card(
        "perfunctory", "/pərˈfʌŋktəri/",
        "(tính từ) chiếu lệ, qua loa đại khái cho xong việc",
        "He gave the report only a perfunctory glance before signing the approval form.",
        "Anh ta chỉ liếc nhìn bản báo cáo một cách chiếu lệ trước khi ký vào đơn phê duyệt.",
        ["sat", "digital-sat", "verbal"]
    ),
    make_card(
        "fastidious", "/fæˈstɪdiəs/",
        "(tính từ) tỉ mỉ, kỹ tính, cầu toàn đến từng chi tiết nhỏ",
        "The conservator was so fastidious that restoring a single square inch of canvas took days.",
        "Chuyên gia phục chế kỹ tính đến mức việc khôi phục một inch vuông tranh vải bố mất hàng ngày trời.",
        ["sat", "digital-sat", "verbal"]
    ),
    make_card(
        "quintessential", "/ˌkwɪntɪˈsenʃl/",
        "(tính từ) tinh túy nhất, tiêu biểu và điển hình nhất cho một phẩm chất",
        "Her disciplined work ethic made her the quintessential scholar-athlete.",
        "Đạo đức làm việc kỷ luật đã biến cô ấy trở thành hình mẫu tiêu biểu nhất của một vận động viên kiêm học giả.",
        ["sat", "digital-sat", "verbal"]
    ),
    make_card(
        "idiosyncratic", "/ˌɪdiəsɪŋˈkrætɪk/",
        "(tính từ) mang nét cá tính riêng biệt, lập dị hoặc độc đáo khác thường",
        "The composer's idiosyncratic notation style initially confused traditional orchestral musicians.",
        "Lối ký âm mang đậm nét riêng khác thường của nhà soạn nhạc ban đầu đã làm bối rối các nhạc công dàn nhạc truyền thống.",
        ["sat", "digital-sat", "verbal"]
    ),
    make_card(
        "tenuous", "/ˈtenjuəs/",
        "(tính từ) mong manh, lỏng lẻo, thiếu cơ sở vững chắc",
        "The prosecutor's argument relied on a tenuous connection between two coincidental events.",
        "Lập luận của công tố viên dựa trên mối liên hệ mong manh giữa hai sự kiện trùng hợp ngẫu nhiên.",
        ["sat", "digital-sat", "verbal"]
    ),
    make_card(
        "conspicuous", "/kənˈspɪkjuəs/",
        "(tính từ) dễ thấy, đập ngay vào mắt, nổi bật",
        "Bright orange plumage makes the male bird conspicuous against the dark forest canopy.",
        "Bộ lông màu cam rực rỡ khiến chú chim trống nổi bật rõ rệt trên nền tán rừng tối màu.",
        ["sat", "digital-sat", "verbal"]
    ),
    make_card(
        "clandestine", "/klænˈdestɪn/",
        "(tính từ) bí mật, lén lút (thường liên quan đến hoạt động ngầm)",
        "Journalists uncovered a clandestine meeting between rival corporate lobbyists.",
        "Các nhà báo đã phanh phui một cuộc gặp gỡ bí mật giữa các nhà vận động hành lang của hai tập đoàn đối thủ.",
        ["sat", "digital-sat", "verbal"]
    ),
    make_card(
        "surreptitious", "/ˌsɜːrəpˈtɪʃəs/",
        "(tính từ) lén lút, giấu giếm để không bị phát hiện",
        "She cast a surreptitious glance at her watch during the lengthy keynote speech.",
        "Cô ấy lén nhìn đồng hồ đeo tay trong suốt bài diễn văn chính dài lê thê.",
        ["sat", "digital-sat", "verbal"]
    ),
    make_card(
        "unprecedented", "/ʌnˈpresɪdentɪd/",
        "(tính từ) chưa từng có tiền lệ trong lịch sử",
        "The telescope captured images of distant galaxies with unprecedented clarity.",
        "Kính viễn vọng đã ghi lại hình ảnh của những thiên hà xa xôi với độ sắc nét chưa từng có tiền lệ.",
        ["sat", "digital-sat", "verbal"]
    ),
    make_card(
        "anachronistic", "/əˌnækrəˈnɪstɪk/",
        "(tính từ) sai lệch niên đại lịch sử; lỗi thời không hợp thời đại",
        "A wristwatch visible on a Roman gladiator's arm was a glaring anachronistic error in the movie.",
        "Chiếc đồng hồ đeo tay lộ ra trên tay võ sĩ giác đấu La Mã là một lỗi sai niên đại rõ mồn một trong bộ phim.",
        ["sat", "digital-sat", "verbal"]
    ),
    make_card(
        "capricious", "/kəˈprɪʃəs/",
        "(tính từ) thất thường, hay thay đổi bất chợt khó lường",
        "Sailors respected the capricious mountain winds that could turn a calm lake into a tempest.",
        "Các thủy thủ luôn dè chừng những cơn gió núi thất thường có thể biến mặt hồ phẳng lặng thành bão tố.",
        ["sat", "digital-sat", "verbal"]
    ),
    make_card(
        "dogmatic", "/dɔːɡˈmætɪk/",
        "(tính từ) giáo điều, bảo thủ, áp đặt quan điểm như chân lý không thể bàn cãi",
        "True scientific inquiry requires open-mindedness rather than dogmatic adherence to old theories.",
        "Sự tìm tòi khoa học chân chính đòi hỏi tư duy cởi mở hơn là sự bám chấp giáo điều vào các lý thuyết cũ.",
        ["sat", "digital-sat", "verbal"]
    ),
    make_card(
        "equivocal", "/ɪˈkwɪvəkl/",
        "(tính từ) nước đôi, mập mờ, cố tình nói không rõ ràng để né tránh cam kết",
        "The spokesperson gave an equivocal answer when pressed about the upcoming merger.",
        "Người phát ngôn đã đưa ra một câu trả lời nước đôi khi bị chất vấn gắt gao về vụ sáp nhập sắp tới.",
        ["sat", "digital-sat", "verbal"]
    ),
    make_card(
        "gregarious", "/ɡrɪˈɡeriəs/",
        "(tính từ) thích giao du, hòa đồng; sống theo bầy đàn",
        "Unlike solitary leopards, lions are gregarious predators that hunt in cooperative prides.",
        "Không giống loài báo hoa mai sống đơn độc, sư tử là loài săn mồi sống theo bầy đàn và hợp tác khi đi săn.",
        ["sat", "digital-sat", "verbal"]
    ),
    make_card(
        "laconic", "/ləˈkɑːnɪk/",
        "(tính từ) kiệm lời, ngắn gọn súc tích",
        "Known for his laconic style, the coach replied to the reporter's long question with a single word.",
        "Nổi tiếng với phong cách kiệm lời, vị huấn luyện viên đáp lại câu hỏi dài của phóng viên chỉ bằng một từ duy nhất.",
        ["sat", "digital-sat", "verbal"]
    ),
    make_card(
        "meticulous", "/məˈtɪkjələs/",
        "(tính từ) tỉ mỉ, chu đáo, cẩn trọng từng chi tiết",
        "The watchmaker's meticulous craftsmanship ensured that every gear meshed flawlessly.",
        "Tay nghề tỉ mỉ của người thợ đồng hồ đảm bảo mọi bánh răng đều ăn khớp hoàn hảo.",
        ["sat", "digital-sat", "verbal"]
    ),
    make_card(
        "transient", "/ˈtrænʃnt/",
        "(tính từ) nhất thời, thoáng qua, không kéo dài lâu",
        "Fortunately, the side effects of the medication proved transient and subsided within hours.",
        "May mắn thay, tác dụng phụ của thuốc chỉ là nhất thời và đã thuyên giảm trong vòng vài giờ.",
        ["sat", "digital-sat", "verbal"]
    ),
    make_card(
        "venerable", "/ˈvenərəbl/",
        "(tính từ) đáng kính trọng (vì tuổi tác, trí tuệ hoặc lịch sử lâu đời)",
        "The venerable university library houses manuscripts dating back eight centuries.",
        "Thư viện đại học lâu đời đáng kính này lưu giữ những bản thảo có niên đại từ tám thế kỷ trước.",
        ["sat", "digital-sat", "verbal"]
    ),
    make_card(
        "zealous", "/ˈzeləs/",
        "(tính từ) nhiệt huyết, sốt sắng, hăng hái cuồng nhiệt",
        "A zealous advocate for wildlife protection, she campaigned tirelessly to establish the sanctuary.",
        "Là một người ủng hộ nhiệt thành cho bảo vệ động vật hoang dã, bà đã vận động không mệt mỏi để thành lập khu bảo tồn.",
        ["sat", "digital-sat", "verbal"]
    ),

    # Subtopic 2: Động từ phân tích & Phản biện học thuật (25 cards)
    make_card(
        "corroborate", "/kəˈrɑːbəreɪt/",
        "(động từ) củng cố, chứng thực (một giả thuyết hoặc lời khai bằng bằng chứng bổ sung)",
        "Ice-core samples from Antarctica corroborate the climate trends recorded in tree rings.",
        "Các mẫu lõi băng từ Nam Cực chứng thực cho xu hướng khí hậu được ghi nhận qua các vòng gỗ.",
        ["sat", "digital-sat", "reading"]
    ),
    make_card(
        "substantiate", "/səbˈstænʃieɪt/",
        "(động từ) chứng minh bằng chứng cứ xác thực",
        "The journalist refused to publish the allegation until she could substantiate it with documents.",
        "Nhà báo từ chối đăng tải cáo buộc cho đến khi cô có thể chứng minh nó bằng các tài liệu xác thực.",
        ["sat", "digital-sat", "reading"]
    ),
    make_card(
        "refute", "/rɪˈfjuːt/",
        "(động từ) bác bỏ hoàn toàn (một luận điểm hoặc sai lầm bằng lý lẽ/bằng chứng)",
        "Galileo's telescopic observations helped refute the geocentric model of the solar system.",
        "Những quan sát qua kính thiên văn của Galileo đã giúp bác bỏ mô hình thuyết địa tâm của hệ mặt trời.",
        ["sat", "digital-sat", "reading"]
    ),
    make_card(
        "repudiate", "/rɪˈpjuːdieɪt/",
        "(động từ) khước từ, bác bỏ, không công nhận giá trị hoặc thẩm quyền",
        "Later in life, the philosopher wrote an essay to repudiate the radical views of his youth.",
        "Vào cuối đời, vị triết gia đã viết một tiểu luận nhằm khước từ những quan điểm cực đoan thời trẻ của mình.",
        ["sat", "digital-sat", "reading"]
    ),
    make_card(
        "bolster", "/ˈboʊlstər/",
        "(động từ) củng cố, nâng đỡ, tiếp thêm sức mạnh (cho lập luận hoặc tinh thần)",
        "The author cites three longitudinal studies to bolster her claim about bilingual education.",
        "Tác giả trích dẫn ba nghiên cứu dọc để củng cố luận điểm của mình về giáo dục song ngữ.",
        ["sat", "digital-sat", "reading"]
    ),
    make_card(
        "undermine", "/ˌʌndərˈmaɪn/",
        "(động từ) làm suy yếu ngầm, làm lung lay nền tảng (lập luận, uy tín, niềm tin)",
        "Inconsistent experimental procedures threatened to undermine the credibility of the entire study.",
        "Quy trình thí nghiệm thiếu nhất quán có nguy cơ làm suy yếu độ tin cậy của toàn bộ nghiên cứu.",
        ["sat", "digital-sat", "reading"]
    ),
    make_card(
        "exacerbate", "/ɪɡˈzæsərbeɪt/",
        "(động từ) làm trầm trọng thêm (một vấn đề, khủng hoảng hoặc bệnh lý)",
        "Prolonged drought and high winds exacerbated the spread of the forest fire.",
        "Hạn hán kéo dài và gió lớn đã làm trầm trọng thêm sự lan rộng của đám cháy rừng.",
        ["sat", "digital-sat", "reading"]
    ),
    make_card(
        "ameliorate", "/əˈmiːliəreɪt/",
        "(động từ) cải thiện, làm giảm bớt mức độ tồi tệ của một tình trạng khó khăn",
        "Targeted debt relief programs helped ameliorate the economic hardship faced by rural farmers.",
        "Các chương trình giãn nợ có mục tiêu đã giúp cải thiện tình cảnh khó khăn kinh tế của nông dân vùng quê.",
        ["sat", "digital-sat", "reading"]
    ),
    make_card(
        "alleviate", "/əˈliːvieɪt/",
        "(động từ) làm dịu bớt, giảm nhẹ (nỗi đau, gánh nặng, sự thiếu hụt)",
        "Opening the new bypass bridge should alleviate rush-hour bottlenecks along the river.",
        "Việc thông xe cây cầu vượt mới sẽ làm giảm nhẹ tình trạng ắt tắc giờ cao điểm dọc bờ sông.",
        ["sat", "digital-sat", "reading"]
    ),
    make_card(
        "engender", "/ɪnˈdʒendər/",
        "(động từ) sinh ra, khơi dậy, tạo ra (một cảm xúc, bầu không khí hoặc tình huống)",
        "Transparent communication from leadership tends to engender trust among employees.",
        "Sự giao tiếp minh bạch từ ban lãnh đạo thường tạo dựng được niềm tin nơi đội ngũ nhân viên.",
        ["sat", "digital-sat", "reading"]
    ),
    make_card(
        "precipitate", "/prɪˈsɪpɪteɪt/",
        "(động từ) châm ngòi, đẩy nhanh một sự kiện (thường là khủng hoảng/biến cố) xảy ra sớm hơn",
        "The sudden collapse of the investment bank precipitated a global credit crunch.",
        "Sự sụp đổ đột ngột của ngân hàng đầu tư đã châm ngòi cho cuộc khủng hoảng tín dụng toàn cầu.",
        ["sat", "digital-sat", "reading"]
    ),
    make_card(
        "delineate", "/dɪˈlɪnieɪt/",
        "(động từ) phác họa rõ nét, vạch rõ ranh giới hoặc mô tả chi tiết",
        "The treaty carefully delineates the maritime boundary between the two island nations.",
        "Hiệp ước vạch rõ chi tiết ranh giới trên biển giữa hai quốc đảo.",
        ["sat", "digital-sat", "reading"]
    ),
    make_card(
        "elucidate", "/ɪˈluːsɪdeɪt/",
        "(động từ) làm sáng tỏ, giải thích rõ một vấn đề phức tạp",
        "Diagrams in the textbook help elucidate the stages of mitosis for introductory students.",
        "Các sơ đồ trong sách giáo khoa giúp làm sáng tỏ các giai đoạn nguyên phân cho sinh viên năm nhất.",
        ["sat", "digital-sat", "reading"]
    ),
    make_card(
        "extrapolate", "/ɪkˈstræpəleɪt/",
        "(động từ) ngoại suy, suy đoán xu hướng tương lai từ dữ liệu đã biết",
        "Demographers extrapolate future population growth from current fertility and mortality trends.",
        "Các nhà nhân khẩu học ngoại suy mức tăng dân số tương lai từ xu hướng sinh và tử hiện tại.",
        ["sat", "digital-sat", "reading"]
    ),
    make_card(
        "juxtapose", "/ˌdʒʌkstəˈpoʊz/",
        "(động từ) đặt cạnh nhau để làm nổi bật sự tương phản",
        "In the exhibition, the curator juxtaposed ancient bronze masks with modern neon sculptures.",
        "Trong buổi triển lãm, giám tuyển đã đặt những chiếc mặt nạ đồng cổ đại cạnh các tác phẩm điêu khắc đèn neon hiện đại.",
        ["sat", "digital-sat", "reading"]
    ),
    make_card(
        "scrutinize", "/ˈskruːtənaɪz/",
        "(động từ) săm soi, xem xét và kiểm tra cực kỳ kỹ lưỡng",
        "Forensic accountants scrutinized every ledger entry to trace the missing funds.",
        "Các kế toán pháp y đã rà soát kỹ lưỡng từng bút toán trên sổ cái để truy tìm khoản tiền bị thất thoát.",
        ["sat", "digital-sat", "reading"]
    ),
    make_card(
        "vindicate", "/ˈvɪndɪkeɪt/",
        "(động từ) minh oan; chứng minh ai đó hoặc lý thuyết nào đó là hoàn toàn đúng đắn sau khi bị nghi ngờ",
        "Decades after her theory was dismissed, continental drift was fully vindicated by ocean-floor mapping.",
        "Hàng thập kỷ sau khi lý thuyết bị bác bỏ, thuyết trôi dạt lục địa đã được chứng minh hoàn toàn đúng đắn nhờ lập bản đồ đáy đại dương.",
        ["sat", "digital-sat", "reading"]
    ),
    make_card(
        "disseminate", "/dɪˈsemɪneɪt/",
        "(động từ) phổ biến, truyền bá rộng rãi (thông tin, tri thức, học thuyết)",
        "Scientific journals exist to disseminate peer-reviewed findings to the global research community.",
        "Các tạp chí khoa học tồn tại nhằm phổ biến các kết quả nghiên cứu đã qua bình duyệt tới cộng đồng khoa học toàn cầu.",
        ["sat", "digital-sat", "reading"]
    ),
    make_card(
        "supersede", "/ˌsuːpərˈsiːd/",
        "(động từ) thay thế thứ gì đó đã trở nên cũ kỹ hoặc lỗi thời",
        "Fiber-optic cables have largely superseded copper wires for high-speed data transmission.",
        "Cáp quang về cơ bản đã thay thế dây đồng trong việc truyền tải dữ liệu tốc độ cao.",
        ["sat", "digital-sat", "reading"]
    ),
    make_card(
        "reconcile", "/ˈrekənsaɪl/",
        "(động từ) dung hòa hai quan điểm tưởng chừng mâu thuẫn; hòa giải",
        "Physicists continue to seek a unified theory that can reconcile relativity with quantum mechanics.",
        "Các nhà vật lý tiếp tục tìm kiếm một lý thuyết thống nhất có thể dung hòa thuyết tương đối với cơ học lượng tử.",
        ["sat", "digital-sat", "reading"]
    ),
    make_card(
        "postulate", "/ˈpɑːstʃəleɪt/",
        "(động từ/danh từ) đưa ra giả định/tiên đề làm cơ sở lập luận",
        "Astronomers postulated the existence of dark matter to explain the rotational speed of galaxies.",
        "Các nhà thiên văn học đã đưa ra giả thuyết về sự tồn tại của vật chất tối để giải thích tốc độ quay của các thiên hà.",
        ["sat", "digital-sat", "reading"]
    ),
    make_card(
        "circumvent", "/ˌsɜːrkəmˈvent/",
        "(động từ) lách qua, tìm cách né tránh hoặc vượt qua một rào cản/quy định một cách khéo léo",
        "Engineers designed a secondary cooling loop to circumvent the risk of valve failure.",
        "Các kỹ sư đã thiết kế một vòng làm mát phụ để né tránh rủi ro hỏng van.",
        ["sat", "digital-sat", "reading"]
    ),
    make_card(
        "galvanize", "/ˈɡælvənaɪz/",
        "(động từ) khích lệ mạnh mẽ, thúc đẩy ai đó hành động ngay lập tức",
        "The documentary on ocean plastic galvanized thousands of volunteers to join coastal cleanups.",
        "Bộ phim tài liệu về rác thải nhựa đại dương đã thôi thúc hàng nghìn tình nguyện viên tham gia dọn sạch bờ biển.",
        ["sat", "digital-sat", "reading"]
    ),
    make_card(
        "polarize", "/ˈpoʊləraɪz/",
        "(động từ) gây phân cực, chia rẽ dư luận thành hai thái cực đối lập gay gắt",
        "The proposed highway project polarized residents into fierce supporters and vocal opponents.",
        "Dự án đường cao tốc được đề xuất đã làm phân cực cư dân thành hai phe ủng hộ nhiệt thành và phản đối kịch liệt.",
        ["sat", "digital-sat", "reading"]
    ),
    make_card(
        "proliferate", "/prəˈlɪfəreɪt/",
        "(động từ) sinh sôi, phát triển và nhân rộng nhanh chóng về số lượng",
        "Independent coffee roasters began to proliferate across the historic arts district.",
        "Các tiệm rang xay cà phê độc lập bắt đầu mọc lên nhanh chóng khắp khu phố nghệ thuật lịch sử.",
        ["sat", "digital-sat", "reading"]
    ),

    # Subtopic 3: Tính từ miêu tả tính cách & Thái độ tác giả (25 cards)
    make_card(
        "didactic", "/daɪˈdæktɪk/",
        "(tính từ) mang tính giáo huấn, dạy đời (thường nói về văn chương/nghệ thuật)",
        "Aesop's fables are intentionally didactic, concluding each story with a clear moral lesson.",
        "Truyện ngụ ngôn của Aesop mang tính giáo huấn có chủ đích, khép lại mỗi câu chuyện bằng một bài học đạo đức rõ ràng.",
        ["sat", "digital-sat", "verbal"]
    ),
    make_card(
        "supercilious", "/ˌsuːpərˈsɪliəs/",
        "(tính từ) khinh khỉnh, kênh kiệu, ra vẻ bề trên",
        "The critic's supercilious tone alienated readers who enjoyed popular detective fiction.",
        "Giọng điệu khinh khỉnh của nhà phê bình đã làm mất lòng những độc giả yêu thích tiểu thuyết trinh thám đại chúng.",
        ["sat", "digital-sat", "verbal"]
    ),
    make_card(
        "magnanimous", "/mæɡˈnænɪməs/",
        "(tính từ) cao thượng, độ lượng, rộng lượng (nhất là với đối thủ đã thua cuộc)",
        "The champion was magnanimous in victory, praising the skill and grit of her challenger.",
        "Nhà vô địch rất cao thượng trong chiến thắng, hết lời ca ngợi kỹ năng và bản lĩnh của đối thủ.",
        ["sat", "digital-sat", "verbal"]
    ),
    make_card(
        "obstinate", "/ˈɑːbstɪnət/",
        "(tính từ) bướng bỉnh, ngoan cố, khăng khăng không chịu thay đổi ý kiến",
        "Despite mounting evidence to the contrary, he remained obstinate in his outdated beliefs.",
        "Bất chấp ngày càng nhiều bằng chứng ngược lại, ông ta vẫn ngoan cố giữ những niềm tin lỗi thời của mình.",
        ["sat", "digital-sat", "verbal"]
    ),
    make_card(
        "recalcitrant", "/rɪˈkælsɪtrənt/",
        "(tính từ) cứng đầu, bất hợp tác, chống đối quy tắc hoặc thẩm quyền",
        "The recalcitrant witness repeatedly refused to answer the committee's questions.",
        "Nhân chứng bất hợp tác liên tục từ chối trả lời các câu hỏi của ủy ban.",
        ["sat", "digital-sat", "verbal"]
    ),
    make_card(
        "deferential", "/ˌdefəˈrenʃl/",
        "(tính từ) cung kính, lễ phép, bày tỏ sự tôn trọng sâu sắc",
        "Junior researchers were deferential toward the Nobel laureate during the seminar.",
        "Các nhà nghiên cứu trẻ tuổi giữ thái độ kính trọng đối với chủ nhân giải Nobel trong suốt buổi hội thảo.",
        ["sat", "digital-sat", "verbal"]
    ),
    make_card(
        "reverent", "/ˈrevərənt/",
        "(tính từ) tôn kính, thành kính trang nghiêm",
        "Visitors spoke in reverent whispers as they walked through the ancient cathedral.",
        "Du khách nói chuyện bằng giọng thì thầm tôn kính khi bước đi trong ngôi nhà thờ cổ kính.",
        ["sat", "digital-sat", "verbal"]
    ),
    make_card(
        "cynical", "/ˈsɪnɪkl/",
        "(tính từ) hoài nghi chua chát (tin rằng con người chỉ hành động vì tư lợi)",
        "Years of broken political promises left many voters cynical about campaign pledges.",
        "Nhiều năm chứng kiến những lời hứa chính trị bị thất hứa đã khiến nhiều cử tri hoài nghi chua chát về các cam kết tranh cử.",
        ["sat", "digital-sat", "verbal"]
    ),
    make_card(
        "sardonic", "/sɑːrˈdɑːnɪk/",
        "(tính từ) mỉa mai cay độc, châm biếm chua cay",
        "His sardonic wit made him a feared columnist among local politicians.",
        "Sự dí dỏm châm biếm sâu cay đã biến ông thành cây bút bình luận đáng gờm đối với các chính trị gia địa phương.",
        ["sat", "digital-sat", "verbal"]
    ),
    make_card(
        "apathetic", "/ˌæpəˈθetɪk/",
        "(tính từ) thờ ơ, lãnh đạm, hoàn toàn không quan tâm",
        "Organizers worried that an apathetic public would result in record-low voter turnout.",
        "Ban tổ chức lo ngại rằng thái độ thờ ơ của công chúng sẽ dẫn đến tỷ lệ cử tri đi bầu thấp kỷ lục.",
        ["sat", "digital-sat", "verbal"]
    ),
    make_card(
        "indifferent", "/ɪnˈdɪfrənt/",
        "(tính từ) dửng dưng, không bận tâm, không thiên vị",
        "The cat remained utterly indifferent to the expensive toys scattered across the rug.",
        "Chú mèo vẫn hoàn toàn dửng dưng trước những món đồ chơi đắt tiền vương vãi trên tấm thảm.",
        ["sat", "digital-sat", "verbal"]
    ),
    make_card(
        "belligerent", "/bəˈlɪdʒərənt/",
        "(tính từ) hiếu chiến, hung hăng, thích gây gổ",
        "The diplomat's calm demeanor defused the belligerent rhetoric of the opposing delegation.",
        "Phong thái điềm tĩnh của nhà ngoại giao đã làm dịu đi giọng điệu hiếu chiến của phái đoàn đối phương.",
        ["sat", "digital-sat", "verbal"]
    ),
    make_card(
        "pugnacious", "/pʌɡˈneɪʃəs/",
        "(tính từ) thích tranh cãi, hay gây hấn, hiếu thắng",
        "Known for his pugnacious debating style, the lawyer challenged every minor procedural point.",
        "Nổi tiếng với lối tranh luận gay gắt, vị luật sư đã phản bác từng điểm thủ tục nhỏ nhất.",
        ["sat", "digital-sat", "verbal"]
    ),
    make_card(
        "conciliatory", "/kənˈsɪliətɔːri/",
        "(tính từ) mang tính hòa giải, nhượng bộ để xoa dịu căng thẳng",
        "In a conciliatory gesture, management offered to resume talks with the labor union.",
        "Trong một động thái hòa giải, ban giám đốc đã đề nghị nối lại đàm phán với công đoàn lao động.",
        ["sat", "digital-sat", "verbal"]
    ),
    make_card(
        "candor", "/ˈkændər/",
        "(danh từ) sự thẳng thắn, bộc trực và chân thành",
        "Shareholders appreciated the chief executive's refreshing candor about the third-quarter losses.",
        "Các cổ đông đánh cao sự thẳng thắn chân thành của vị tổng giám đốc về khoản lỗ quý ba.",
        ["sat", "digital-sat", "verbal"]
    ),
    make_card(
        "ebullient", "/ɪˈbʊliənt/",
        "(tính từ) sôi nổi, tràn đầy năng lượng và sự phấn khởi",
        "The ebullient crowd cheered wildly as the home team lifted the championship trophy.",
        "Đám đông tràn đầy phấn khích reo hò cuồng nhiệt khi đội chủ nhà nâng cao chiếc cúp vô địch.",
        ["sat", "digital-sat", "verbal"]
    ),
    make_card(
        "sanguine", "/ˈsæŋɡwɪn/",
        "(tính từ) lạc quan, tin tưởng vào tương lai tốt đẹp dù đang trong hoàn cảnh khó khăn",
        "Even after the initial setback, the lead engineer remained sanguine about meeting the launch date.",
        "Ngay cả sau trở ngại ban đầu, kỹ sư trưởng vẫn giữ thái độ lạc quan về việc kịp ngày phóng.",
        ["sat", "digital-sat", "verbal"]
    ),
    make_card(
        "melancholic", "/ˌmelənˈkɑːlɪk/",
        "(tính từ) u sầu, man mác buồn",
        "The cello solo lent a deeply melancholic atmosphere to the final scene of the play.",
        "Khúc độc tấu đàn cello mang lại bầu không khí u sầu sâu lắng cho cảnh cuối của vở kịch.",
        ["sat", "digital-sat", "verbal"]
    ),
    make_card(
        "trepidation", "/ˌtrepɪˈdeɪʃn/",
        "(danh từ) nỗi lo sợ, sự phập phồng bất an trước điều sắp xảy ra",
        "First-time soloists often step onto the concert stage with a mixture of excitement and trepidation.",
        "Những nghệ sĩ độc tấu lần đầu thường bước lên sân khấu hòa nhạc với tâm trạng pha trộn giữa háo hức và phập phồng lo âu.",
        ["sat", "digital-sat", "verbal"]
    ),
    make_card(
        "vociferous", "/voʊˈsɪfərəs/",
        "(tính từ) lớn tiếng, ồn ào và quyết liệt khi bày tỏ ý kiến phản đối",
        "Vociferous objections from neighborhood associations forced the developer to scale back the tower.",
        "Sự phản đối kịch liệt và lớn tiếng từ các hội dân phố đã buộc chủ đầu tư phải thu nhỏ quy mô tòa tháp.",
        ["sat", "digital-sat", "verbal"]
    ),
    make_card(
        "taciturn", "/ˈtæsɪtɜːrn/",
        "(tính từ) trầm lặng, ít nói trong giao tiếp hàng ngày",
        "Though taciturn at social gatherings, the novelist expressed profound emotion through his prose.",
        "Dù trầm lặng ít nói trong các buổi tụ họp xã giao, tiểu thuyết gia lại bộc lộ cảm xúc sâu sắc qua từng trang văn.",
        ["sat", "digital-sat", "verbal"]
    ),
    make_card(
        "audacious", "/ɔːˈdeɪʃəs/",
        "(tính từ) táo bạo, dám nghĩ dám làm bất chấp rủi ro",
        "The explorer proposed an audacious winter crossing of the Antarctic plateau.",
        "Nhà thám hiểm đã đề xuất một hành trình vượt cao nguyên Nam Cực đầy táo bạo vào giữa mùa đông.",
        ["sat", "digital-sat", "verbal"]
    ),
    make_card(
        "intrepid", "/ɪnˈtrepɪd/",
        "(tính từ) gan dạ, quả cảm, không hề nao núng trước hiểm nguy",
        "Intrepid mountaineers scaled the sheer granite cliff despite freezing gales.",
        "Những nhà leo núi quả cảm đã chinh phục vách đá hoa cương dựng đứng bất chấp gió lốc lạnh buốt.",
        ["sat", "digital-sat", "verbal"]
    ),
    make_card(
        "sycophantic", "/ˌsɪkəˈfæntɪk/",
        "(tính từ) xu nịnh, bợ đỡ người có quyền thế để trục lợi",
        "A wise leader values honest critique over sycophantic praise from advisors.",
        "Một nhà lãnh đạo sáng suốt trân trọng những lời phê bình trung thực hơn là sự tán dương xu nịnh từ các cố vấn.",
        ["sat", "digital-sat", "verbal"]
    ),
    make_card(
        "altruistic", "/ˌæltruˈɪstɪk/",
        "(tính từ) vị tha, vô tư vì lợi ích của người khác",
        "Her decision to donate the patent rights to public hospitals was purely altruistic.",
        "Quyết định hiến tặng bản quyền sáng chế cho các bệnh viện công của bà hoàn toàn xuất phát từ lòng vị tha.",
        ["sat", "digital-sat", "verbal"]
    ),

    # Subtopic 4: Từ nối & Cấu trúc lập luận nâng cao (25 cards)
    make_card(
        "notwithstanding", "/ˌnɑːtwɪθˈstændɪŋ/",
        "(giới từ/trạng từ) bất chấp, mặc dù; tuy nhiên",
        "Notwithstanding the harsh arctic climate, indigenous communities thrived there for millennia.",
        "Bất chấp khí hậu Bắc Cực khắc nghiệt, các cộng đồng bản địa vẫn sinh sôi phát triển tại đó suốt hàng thiên niên kỷ.",
        ["sat", "digital-sat", "reading"]
    ),
    make_card(
        "concomitant", "/kənˈkɑːmɪtənt/",
        "(tính từ/danh từ) đi kèm, song hành như một hệ quả tự nhiên",
        "Rapid industrialization brought economic wealth along with concomitant environmental challenges.",
        "Quá trình công nghiệp hóa nhanh chóng mang lại sự thịnh vượng kinh tế cùng với những thách thức môi trường đi kèm.",
        ["sat", "digital-sat", "reading"]
    ),
    make_card(
        "dichotomy", "/daɪˈkɑːtəmi/",
        "(danh từ) sự phân đôi đối lập rõ rệt giữa hai khái niệm hoặc phạm trù",
        "Modern biologists reject a rigid dichotomy between nature and nurture.",
        "Các nhà sinh học hiện đại bác bỏ sự phân chia đối lập cứng nhắc giữa yếu tố bẩm sinh và môi trường nuôi dưỡng.",
        ["sat", "digital-sat", "reading"]
    ),
    make_card(
        "paradox", "/ˈpærədɑːks/",
        "(danh từ) nghịch lý (một phát biểu hoặc hiện tưởng chừng mâu thuẫn nhưng lại chứa sự thật)",
        "It is a curious paradox that having too many choices can make consumers less satisfied.",
        "Có một nghịch lý kỳ lạ là việc có quá nhiều lựa chọn lại có thể khiến người tiêu dùng kém hài lòng hơn.",
        ["sat", "digital-sat", "reading"]
    ),
    make_card(
        "antithesis", "/ænˈtɪθəsɪs/",
        "(danh từ) sự đối lập hoàn toàn, mặt đối nghịch trực tiếp",
        "Rigid censorship is the very antithesis of open academic inquiry.",
        "Sự kiểm duyệt cứng nhắc chính là mặt đối lập hoàn toàn của tinh thần tự do nghiên cứu học thuật.",
        ["sat", "digital-sat", "reading"]
    ),
    make_card(
        "anomaly", "/əˈnɑːməli/",
        "(danh từ) sự bất thường, ngoại lệ lệch khỏi quy luật chung",
        "A warm afternoon in mid-January was a pleasant weather anomaly for the northern city.",
        "Một buổi chiều ấm áp vào giữa tháng Giêng là một hiện tượng thời tiết khác thường dễ chịu đối với thành phố phương bắc.",
        ["sat", "digital-sat", "reading"]
    ),
    make_card(
        "paradigm", "/ˈpærədaɪm/",
        "(danh từ) hệ hình tư duy, khuôn mẫu lý thuyết chuẩn mực",
        "Plate tectonics provided a new geological paradigm that explained earthquakes and volcanism.",
        "Thuyết kiến tạo mảng đã cung cấp một hệ hình địa chất mới giúp giải thích hiện tượng động đất và núi lửa.",
        ["sat", "digital-sat", "reading"]
    ),
    make_card(
        "conjecture", "/kənˈdʒektʃər/",
        "(danh từ/động từ) sự phỏng đoán khi chưa đủ bằng chứng xác thực",
        "Without written records from that era, the exact purpose of the stone circle remains a matter of conjecture.",
        "Do không có tư liệu thành văn từ thời kỳ đó, mục đích chính xác của vòng tròn đá vẫn chỉ dừng lại ở sự phỏng đoán.",
        ["sat", "digital-sat", "reading"]
    ),
    make_card(
        "nuance", "/ˈnuːɑːns/",
        "(danh từ) sắc thái tinh tế (trong ngữ nghĩa, biểu cảm hoặc lập luận)",
        "Automated translation tools sometimes miss the cultural nuance embedded in idioms.",
        "Các công cụ dịch tự động đôi khi bỏ lỡ sắc thái văn hóa tinh tế ẩn chứa trong các thành ngữ.",
        ["sat", "digital-sat", "reading"]
    ),
    make_card(
        "ramification", "/ˌræmɪfɪˈkeɪʃn/",
        "(danh từ) hệ lụy, hệ quả phức tạp lan rộng của một quyết định hoặc sự kiện",
        "Policymakers must weigh the long-term economic ramifications of raising interest rates.",
        "Các nhà hoạch định chính sách phải cân nhắc những hệ lụy kinh tế dài hạn của việc tăng lãi suất.",
        ["sat", "digital-sat", "reading"]
    ),
    make_card(
        "panacea", "/ˌpænəˈsiːə/",
        "(danh từ) thuốc tiên chữa bách bệnh; giải pháp vạn năng cho mọi vấn đề",
        "While renewable energy is vital, technology alone is no panacea for ecological degradation.",
        "Dù năng lượng tái tạo rất quan trọng, bản thân công nghệ không phải là giải pháp vạn năng cho sự suy thoái sinh thái.",
        ["sat", "digital-sat", "reading"]
    ),
    make_card(
        "catalyst", "/ˈkætəlɪst/",
        "(danh từ) chất xúc tác; nhân tố thúc đẩy sự thay đổi nhanh chóng",
        "The invention of movable type served as a powerful catalyst for literacy across Europe.",
        "Phát minh ra chữ in rời đóng vai trò như chất xúc tác mạnh mẽ cho sự xóa mù chữ khắp châu Âu.",
        ["sat", "digital-sat", "reading"]
    ),
    make_card(
        "harbinger", "/ˈhɑːrbɪndʒər/",
        "(danh từ) điềm báo trước, dấu hiệu báo hiệu một sự việc sắp tới",
        "In temperate regions, the arrival of robins is celebrated as a harbinger of spring.",
        "Ở các vùng ôn đới, sự xuất hiện của chim cổ đỏ được chào đón như dấu hiệu báo mùa xuân về.",
        ["sat", "digital-sat", "reading"]
    ),
    make_card(
        "precursor", "/priˈkɜːrsər/",
        "(danh từ) tiền thân, cái đi trước mở đường cho sự phát triển của cái sau",
        "The nineteenth-century telegraph was an essential technological precursor to the modern internet.",
        "Máy điện báo thế kỷ mười chín là tiền thân công nghệ thiết yếu mở đường cho mạng Internet hiện đại.",
        ["sat", "digital-sat", "reading"]
    ),
    make_card(
        "vestige", "/ˈvestɪdʒ/",
        "(danh từ) dấu vết, tàn tích còn sót lại của một cái gì đó đang dần biến mất",
        "Ruined stone watchtowers are the last visible vestige of the ancient frontier wall.",
        "Những tháp canh bằng đá đổ nát là dấu vết hữu hình cuối cùng còn sót lại của bức tường biên giới cổ đại.",
        ["sat", "digital-sat", "reading"]
    ),
    make_card(
        "quandary", "/ˈkwɑːndəri/",
        "(danh từ) tình thế tiến thoái lưỡng nan, sự bối rối khó xử",
        "The museum director faced an ethical quandary over whether to return the disputed artifacts.",
        "Giám đốc bảo tàng đối mặt với tình thế khó xử về đạo đức trước việc có nên trao trả các cổ vật đang tranh chấp hay không.",
        ["sat", "digital-sat", "reading"]
    ),
    make_card(
        "impasse", "/ˈɪmpæs/",
        "(danh từ) sự bế tắc hoàn toàn (khi hai bên đàm phán không tìm được tiếng nói chung)",
        "After three days of unproductive talks, a neutral mediator was called in to break the impasse.",
        "Sau ba ngày đàm phán không có kết quả, một người hòa giải trung lập đã được mời đến để phá vỡ thế bế tắc.",
        ["sat", "digital-sat", "reading"]
    ),
    make_card(
        "consensus", "/kənˈsensəs/",
        "(danh từ) sự đồng thuận chung",
        "There is broad scientific consensus that human activity is warming the planet's atmosphere.",
        "Có sự đồng thuận khoa học rộng rãi rằng hoạt động của con người đang làm ấm bầu khí quyển hành tinh.",
        ["sat", "digital-sat", "reading"]
    ),
    make_card(
        "hegemony", "/hɪˈdʒeməni/",
        "(danh từ) quyền bá chủ, sự thống trị áp đảo (về văn hóa, chính trị hoặc kinh tế)",
        "Historians analyzed how maritime trade networks established the city-state's regional hegemony.",
        "Các sử gia đã phân tích cách mạng lưới thương mại hàng hải xác lập vị thế bá chủ khu vực của thành bang này.",
        ["sat", "digital-sat", "reading"]
    ),
    make_card(
        "efficacy", "/ˈefɪkəsi/",
        "(danh từ) tính hiệu nghiệm, khả năng tạo ra kết quả mong muốn",
        "Controlled laboratory tests confirmed the efficacy of the new filtration membrane.",
        "Các thử nghiệm có kiểm soát trong phòng thí nghiệm đã xác nhận tính hiệu nghiệm của màng lọc mới.",
        ["sat", "digital-sat", "reading"]
    ),
    make_card(
        "propensity", "/prəˈpensəti/",
        "(danh từ) khuynh hướng tự nhiên, thiên hướng hay làm gì đó",
        "Humans have an innate cognitive propensity to seek patterns even in random data.",
        "Con người có khuynh hướng nhận thức bẩm sinh là luôn tìm kiếm quy luật ngay cả trong dữ liệu ngẫu nhiên.",
        ["sat", "digital-sat", "reading"]
    ),
    make_card(
        "proclivity", "/proʊˈklɪvəti/",
        "(danh từ) thiên hướng, sở thích nghiêng về một thói quen hoặc hành vi",
        "From an early age, the young prodigy showed a strong proclivity for abstract mathematics.",
        "Ngay từ khi còn nhỏ, thần đồng trẻ tuổi đã bộc lộ thiên hướng mạnh mẽ với toán học trừu tượng.",
        ["sat", "digital-sat", "reading"]
    ),
    make_card(
        "dearth", "/dɜːrθ/",
        "(danh từ) sự khan hiếm, sự thiếu hụt trầm trọng",
        "A dearth of reliable historical records makes reconstructing the kingdom's early years difficult.",
        "Sự khan hiếm tư liệu lịch sử đáng tin cậy khiến việc dựng lại những năm đầu của vương quốc trở nên khó khăn.",
        ["sat", "digital-sat", "reading"]
    ),
    make_card(
        "plethora", "/ˈpleθərə/",
        "(danh từ) sự vô số, một lượng rất lớn (đôi khi quá mức cần thiết)",
        "Digital archives now give students access to a plethora of primary historical documents.",
        "Các kho lưu trữ số hiện nay cho phép sinh viên tiếp cận vô số tài liệu lịch sử gốc.",
        ["sat", "digital-sat", "reading"]
    ),
    make_card(
        "surfeit", "/ˈsɜːrfɪt/",
        "(danh từ) sự dư thừa quá mức",
        "A surfeit of speculative capital in the housing market eventually triggered a price correction.",
        "Sự dư thừa quá mức dòng vốn đầu cơ trên thị trường nhà đất cuối cùng đã dẫn đến một đợt điều chỉnh giá.",
        ["sat", "digital-sat", "reading"]
    ),
]


# ==============================================================================
# DECK 5: THPT QUỐC GIA PHRASAL VERBS & COLLOCATIONS (120 cards)
# ==============================================================================
DECK_05_CARDS = [
    # Subtopic 1: Phrasal Verbs tần suất cao trong đề thi (30 cards)
    make_card(
        "brush up on", "/brʌʃ ʌp ɑːn/",
        "(cụm động từ) ôn lại, trau dồi lại kiến thức hoặc kỹ năng đã học",
        "She enrolled in an intensive course to brush up on her spoken French before the trip.",
        "Cô ấy đã đăng ký một khóa học cấp tốc để ôn lại kỹ năng nói tiếng Pháp trước chuyến đi.",
        ["thpt-quoc-gia", "phrasal-verbs"]
    ),
    make_card(
        "come up with", "/kʌm ʌp wɪð/",
        "(cụm động từ) nảy ra, nghĩ ra (một ý tưởng, giải pháp hoặc kế hoạch)",
        "Our team managed to come up with an innovative solution to reduce plastic packaging.",
        "Nhóm chúng tôi đã nghĩ ra một giải pháp sáng tạo nhằm giảm thiểu bao bì nhựa.",
        ["thpt-quoc-gia", "phrasal-verbs"]
    ),
    make_card(
        "put up with", "/pʊt ʌp wɪð/",
        "(cụm động từ) chịu đựng, nhẫn nhịn điều gì khó chịu",
        "Residents near the airport have to put up with constant aircraft noise.",
        "Cư dân sống gần sân bay phải chịu đựng tiếng ồn máy bay liên tục.",
        ["thpt-quoc-gia", "phrasal-verbs"]
    ),
    make_card(
        "look up to", "/lʊk ʌp tuː/",
        "(cụm động từ) kính trọng, ngưỡng mộ ai đó",
        "Young athletes often look up to veteran champions as role models of perseverance.",
        "Các vận động viên trẻ thường ngưỡng mộ những nhà vô địch kỳ cựu như hình mẫu của sự kiên trì.",
        ["thpt-quoc-gia", "phrasal-verbs"]
    ),
    make_card(
        "look down on", "/lʊk daʊn ɑːn/",
        "(cụm động từ) coi thường, khinh rẻ ai đó",
        "A truly educated person never looks down on those with fewer opportunities.",
        "Một người thực sự có giáo dục không bao giờ coi thường những người có ít cơ hội hơn mình.",
        ["thpt-quoc-gia", "phrasal-verbs"]
    ),
    make_card(
        "cut down on", "/kʌt daʊn ɑːn/",
        "(cụm động từ) cắt giảm, tiêu thụ ít đi (thói quen, chi tiêu, đồ ăn thức uống)",
        "Doctors advised him to cut down on refined sugar and salty snacks.",
        "Các bác sĩ khuyên ông nên cắt giảm đường tinh luyện và đồ ăn vặt nhiều muối.",
        ["thpt-quoc-gia", "phrasal-verbs"]
    ),
    make_card(
        "run out of", "/rʌn aʊt əv/",
        "(cụm động từ) cạn kiệt, hết sạch thứ gì đó",
        "The expedition nearly ran out of fresh drinking water while crossing the desert.",
        "Đoàn thám hiểm suýt cạn sạch nước uống khi băng qua sa mạc.",
        ["thpt-quoc-gia", "phrasal-verbs"]
    ),
    make_card(
        "keep up with", "/kiːp ʌp wɪð/",
        "(cụm động từ) theo kịp, bắt kịp tốc độ hoặc xu hướng",
        "Small retailers struggle to keep up with the rapid pace of e-commerce innovation.",
        "Các nhà bán lẻ nhỏ chật vật để bắt kịp tốc độ đổi mới nhanh chóng của thương mại điện tử.",
        ["thpt-quoc-gia", "phrasal-verbs"]
    ),
    make_card(
        "live up to", "/lɪv ʌp tuː/",
        "(cụm động từ) xứng đáng với, đạt được như kỳ vọng hoặc danh tiếng",
        "The sequel completely lived up to the high expectations of fans and critics alike.",
        "Phần phim tiếp theo hoàn toàn xứng đáng với kỳ vọng cao của cả người hâm mộ lẫn giới phê bình.",
        ["thpt-quoc-gia", "phrasal-verbs"]
    ),
    make_card(
        "get away with", "/ɡet əˈweɪ wɪð/",
        "(cụm động từ) thoát tội, làm sai mà không bị phát hiện hay trừng phạt",
        "No corporation should be allowed to get away with dumping untreated waste into rivers.",
        "Không một tập đoàn nào được phép thoát tội khi xả chất thải chưa qua xử lý xuống sông.",
        ["thpt-quoc-gia", "phrasal-verbs"]
    ),
    make_card(
        "make up for", "/meɪk ʌp fɔːr/",
        "(cụm động từ) đền bù, bù đắp cho sự thiếu hụt hoặc lỗi lầm",
        "Her enthusiasm and quick learning more than made up for her lack of formal experience.",
        "Sự nhiệt tình và khả năng học hỏi nhanh của cô ấy đã bù đắp dư thừa cho việc thiếu kinh nghiệm chính quy.",
        ["thpt-quoc-gia", "phrasal-verbs"]
    ),
    make_card(
        "face up to", "/feɪs ʌp tuː/",
        "(cụm động từ) dũng cảm đối diện và chấp nhận một thực tế khó khăn",
        "We must face up to our responsibilities and take decisive climate action.",
        "Chúng ta phải dũng cảm đối diện với trách nhiệm của mình và hành động quyết liệt vì khí hậu.",
        ["thpt-quoc-gia", "phrasal-verbs"]
    ),
    make_card(
        "go in for", "/ɡoʊ ɪn fɔːr/",
        "(cụm động từ) tham gia một kỳ thi/cuộc thi; đam mê một sở thích",
        "Over five hundred students went in for the national mathematics competition this year.",
        "Hơn năm trăm học sinh đã tham gia kỳ thi toán học toàn quốc năm nay.",
        ["thpt-quoc-gia", "phrasal-verbs"]
    ),
    make_card(
        "fall back on", "/fɔːl bæk ɑːn/",
        "(cụm động từ) cậy nhờ vào, dùng đến phương án dự phòng khi gặp khó khăn",
        "Having a teaching certificate gave him a reliable profession to fall back on.",
        "Có chứng chỉ sư phạm đã mang lại cho anh một nghề nghiệp vững chắc để làm chỗ dựa dự phòng.",
        ["thpt-quoc-gia", "phrasal-verbs"]
    ),
    make_card(
        "do away with", "/duː əˈweɪ wɪð/",
        "(cụm động từ) bãi bỏ, loại bỏ thứ gì không còn phù hợp",
        "The school decided to do away with paper registration forms in favor of an online portal.",
        "Nhà trường đã quyết định loại bỏ mẫu đăng ký bằng giấy để chuyển sang cổng thông tin trực tuyến.",
        ["thpt-quoc-gia", "phrasal-verbs"]
    ),
    make_card(
        "stand in for", "/stænd ɪn fɔːr/",
        "(cụm động từ) làm thay, tạm thời thay thế vị trí của ai đó",
        "The assistant conductor had to stand in for the maestro, who fell ill before the concert.",
        "Trợ lý nhạc trưởng đã phải tạm thời thay thế vị nhạc trưởng chính bị ốm ngay trước buổi hòa nhạc.",
        ["thpt-quoc-gia", "phrasal-verbs"]
    ),
    make_card(
        "turn down", "/tɜːrn daʊn/",
        "(cụm động từ) từ chối (lời mời, lời đề nghị); vặn nhỏ âm lượng",
        "She decided to turn down the lucrative job offer to pursue her master's degree.",
        "Cô ấy đã quyết định từ chối lời mời làm việc hậu hĩnh để theo đuổi bằng thạc sĩ.",
        ["thpt-quoc-gia", "phrasal-verbs"]
    ),
    make_card(
        "call off", "/kɔːl ɔːf/",
        "(cụm động từ) hủy bỏ một sự kiện đã lên lịch",
        "Organizers had to call off the outdoor charity marathon due to a severe thunderstorm.",
        "Ban tổ chức đã phải hủy bỏ giải chạy marathon từ thiện ngoài trời do giông bão dữ dội.",
        ["thpt-quoc-gia", "phrasal-verbs"]
    ),
    make_card(
        "put off", "/pʊt ɔːf/",
        "(cụm động từ) trì hoãn, dời lại sang thời điểm muộn hơn",
        "Never put off preparing for your final exams until the night before.",
        "Đừng bao giờ trì hoãn việc ôn thi cuối kỳ cho đến tận đêm trước ngày thi.",
        ["thpt-quoc-gia", "phrasal-verbs"]
    ),
    make_card(
        "take after", "/teɪk ˈæftər/",
        "(cụm động từ) giống ai đó trong gia đình (về ngoại hình hoặc tính cách)",
        "With her patient temperament and love of painting, she really takes after her grandmother.",
        "Với tính cách kiên nhẫn và niềm yêu thích hội họa, cô bé thực sự giống bà ngoại của mình.",
        ["thpt-quoc-gia", "phrasal-verbs"]
    ),
    make_card(
        "bring about", "/brɪŋ əˈbaʊt/",
        "(cụm động từ) mang lại, dẫn đến, tạo ra sự thay đổi",
        "Solar and wind power have brought about a major transformation in rural energy access.",
        "Điện mặt trời và điện gió đã mang lại một cuộc chuyển đổi lớn trong việc tiếp cận năng lượng ở nông thôn.",
        ["thpt-quoc-gia", "phrasal-verbs"]
    ),
    make_card(
        "carry out", "/ˈkæri aʊt/",
        "(cụm động từ) tiến hành, thực hiện (thí nghiệm, khảo sát, kế hoạch)",
        "Marine biologists carried out a five-year survey of coral reefs in the archipelago.",
        "Các nhà sinh vật học biển đã tiến hành một cuộc khảo sát kéo dài năm năm về các rạn san hô tại quần đảo.",
        ["thpt-quoc-gia", "phrasal-verbs"]
    ),
    make_card(
        "account for", "/əˈkaʊnt fɔːr/",
        "(cụm động từ) chiếm (bao nhiêu phần trăm); giải thích lý do cho điều gì",
        "Renewable sources now account for over forty percent of the country's electricity generation.",
        "Các nguồn năng lượng tái tạo hiện chiếm hơn bốn mươi phần trăm sản lượng điện của cả nước.",
        ["thpt-quoc-gia", "phrasal-verbs"]
    ),
    make_card(
        "pass away", "/pæs əˈweɪ/",
        "(cụm động từ) qua đời (cách nói giảm nói tránh trang trọng)",
        "The beloved poet passed away peacefully at the age of ninety-two.",
        "Nhà thơ đáng kính đã qua đời thanh thản ở tuổi chín mươi hai.",
        ["thpt-quoc-gia", "phrasal-verbs"]
    ),
    make_card(
        "break down", "/breɪk daʊn/",
        "(cụm động từ) bị hỏng máy (xe cộ); suy sụp cảm xúc; phân hủy chất",
        "Our tour bus broke down on the mountain pass, delaying our arrival by three hours.",
        "Xe buýt du lịch của chúng tôi bị hỏng máy trên đèo, làm chậm giờ đến nơi mất ba tiếng.",
        ["thpt-quoc-gia", "phrasal-verbs"]
    ),
    make_card(
        "set up", "/set ʌp/",
        "(cụm động từ) thành lập (công ty, tổ chức); lắp đặt thiết bị",
        "After graduating from university, the two brothers set up a software consulting firm.",
        "Sau khi tốt nghiệp đại học, hai anh em đã thành lập một công ty tư vấn phần mềm.",
        ["thpt-quoc-gia", "phrasal-verbs"]
    ),
    make_card(
        "get over", "/ɡet ˈoʊvər/",
        "(cụm động từ) vượt qua, bình phục sau cơn ốm hoặc cú sốc tinh thần",
        "It took her nearly two weeks to get over the severe bout of seasonal flu.",
        "Cô ấy mất gần hai tuần mới bình phục hoàn toàn sau đợt cúm mùa nặng.",
        ["thpt-quoc-gia", "phrasal-verbs"]
    ),
    make_card(
        "give in", "/ɡɪv ɪn/",
        "(cụm động từ) nhượng bộ, chịu thua sau khi đã cố chống cự",
        "Despite hours of pressure from the opposition, the negotiator refused to give in.",
        "Bất chấp hàng giờ chịu sức ép từ phía đối lập, nhà đàm phán vẫn kiên quyết không nhượng bộ.",
        ["thpt-quoc-gia", "phrasal-verbs"]
    ),
    make_card(
        "look into", "/lʊk ˈɪntuː/",
        "(cụm động từ) điều tra, xem xét kỹ một vấn đề",
        "The aviation authority appointed a committee to look into the cause of the runway incident.",
        "Cục hàng không đã cử một ủy ban điều tra nguyên nhân sự cố trên đường băng.",
        ["thpt-quoc-gia", "phrasal-verbs"]
    ),
    make_card(
        "wipe out", "/waɪp aʊt/",
        "(cụm động từ) xóa sổ, hủy diệt hoàn toàn",
        "Conservationists intervened just in time to prevent the disease from wiping out the rare frog population.",
        "Các nhà bảo tồn đã can thiệp kịp thời để ngăn dịch bệnh xóa sổ quần thể ếch quý hiếm.",
        ["thpt-quoc-gia", "phrasal-verbs"]
    ),

    # Subtopic 2: Collocations cố định với Make, Take, Have, Do (30 cards)
    make_card(
        "make ends meet", "/meɪk endz miːt/",
        "(cụm từ cố định) kiếm đủ tiền trang trải cuộc sống, xoay xở đủ sống",
        "Many part-time students have to budget carefully just to make ends meet.",
        "Nhiều sinh viên làm thêm phải chi tiêu tiết kiệm mới xoay xở đủ trang trải cuộc sống.",
        ["thpt-quoc-gia", "collocations"]
    ),
    make_card(
        "make a contribution", "/meɪk ə ˌkɑːntrɪˈbjuːʃn/",
        "(cụm từ cố định) đóng góp, cống hiến (đi với giới từ to)",
        "Marie Curie made a groundbreaking contribution to the fields of physics and chemistry.",
        "Marie Curie đã có những đóng góp mang tính đột phá cho lĩnh vực vật lý và hóa học.",
        ["thpt-quoc-gia", "collocations"]
    ),
    make_card(
        "make an effort", "/meɪk ən ˈefərt/",
        "(cụm từ cố định) nỗ lực, cố gắng làm điều gì",
        "If everyone makes an effort to sort household waste, recycling rates will soar.",
        "Nếu mỗi người đều nỗ lực phân loại rác sinh hoạt, tỷ lệ tái chế sẽ tăng vọt.",
        ["thpt-quoc-gia", "collocations"]
    ),
    make_card(
        "make allowance for", "/meɪk əˈlaʊəns fɔːr/",
        "(cụm từ cố định) chiếu cố, tính đến các yếu tố đặc thù khi đánh giá",
        "The judges made allowance for the fact that she was the youngest contestant in the finals.",
        "Ban giám khảo đã chiếu cố đến thực tế rằng cô bé là thí sinh nhỏ tuổi nhất trong vòng chung kết.",
        ["thpt-quoc-gia", "collocations"]
    ),
    make_card(
        "make room for", "/meɪk ruːm fɔːr/",
        "(cụm từ cố định) dọn chỗ, nhường không gian hoặc cơ hội cho",
        "We cleared out the old textbooks on the shelf to make room for new reference dictionaries.",
        "Chúng tôi đã dọn bớt sách giáo khoa cũ trên kệ để lấy chỗ xếp các cuốn từ điển tham khảo mới.",
        ["thpt-quoc-gia", "collocations"]
    ),
    make_card(
        "make sense of", "/meɪk sens əv/",
        "(cụm từ cố định) hiểu được, lý giải được một vấn đề phức tạp khó hiểu",
        "Historians spent decades trying to make sense of the symbols on the clay disk.",
        "Các nhà sử học đã dành hàng thập kỷ cố gắng giải mã ý nghĩa các ký hiệu trên chiếc đĩa đất sét.",
        ["thpt-quoc-gia", "collocations"]
    ),
    make_card(
        "make a fuss", "/meɪk ə fʌs/",
        "(cụm từ cố định) làm ầm ĩ, chuyện bé xé ra to",
        "She asked her colleagues not to make a fuss over her retirement party.",
        "Bà nhắn các đồng nghiệp đừng bày vẽ ồn ào về bữa tiệc nghỉ hưu của mình.",
        ["thpt-quoc-gia", "collocations"]
    ),
    make_card(
        "make a fortune", "/meɪk ə ˈfɔːrtʃən/",
        "(cụm từ cố định) kiếm bộn tiền, làm giàu lớn",
        "The young inventor made a fortune by licensing his battery patent to carmakers.",
        "Nhà phát minh trẻ tuổi đã kiếm được một gia tài lớn nhờ cấp phép bằng sáng chế pin cho các hãng xe.",
        ["thpt-quoc-gia", "collocations"]
    ),
    make_card(
        "take advantage of", "/teɪk ədˈvæntɪdʒ əv/",
        "(cụm từ cố định) tận dụng tốt (cơ hội); lợi dụng ai đó",
        "Students should take advantage of the university's free career counseling workshops.",
        "Sinh viên nên tận dụng các buổi hội thảo tư vấn hướng nghiệp miễn phí của nhà trường.",
        ["thpt-quoc-gia", "collocations"]
    ),
    make_card(
        "take into account", "/teɪk ˈɪntuː əˈkaʊnt/",
        "(cụm từ cố định) cân nhắc, tính đến yếu tố gì khi quyết định",
        "Urban planners must take into account seasonal flooding when designing drainage systems.",
        "Các nhà quy hoạch đô thị phải tính đến yếu tố ngập lụt theo mùa khi thiết kế hệ thống thoát nước.",
        ["thpt-quoc-gia", "collocations"]
    ),
    make_card(
        "take for granted", "/teɪk fɔːr ˈɡræntɪd/",
        "(cụm từ cố định) coi là điều hiển nhiên mà không biết trân trọng; mặc định là đúng",
        "We often take clean tap water for granted until a supply disruption occurs.",
        "Chúng ta thường coi nước máy sạch là điều hiển nhiên cho đến khi sự cố gián đoạn nguồn cung xảy ra.",
        ["thpt-quoc-gia", "collocations"]
    ),
    make_card(
        "take pride in", "/teɪk praɪd ɪn/",
        "(cụm từ cố định) tự hào về điều gì",
        "Local artisans take great pride in preserving their centuries-old silk-weaving craft.",
        "Các nghệ nhân địa phương rất tự hào về việc gìn giữ nghề dệt lụa hàng trăm năm tuổi của mình.",
        ["thpt-quoc-gia", "collocations"]
    ),
    make_card(
        "take precedence over", "/teɪk ˈpresɪdəns ˈoʊvər/",
        "(cụm từ cố định) được ưu tiên hơn, quan trọng hơn so với",
        "Passenger safety must always take precedence over strict flight schedules.",
        "Sự an toàn của hành khách phải luôn được đặt lên ưu tiên hàng đầu so với lịch bay cố định.",
        ["thpt-quoc-gia", "collocations"]
    ),
    make_card(
        "take measures", "/teɪk ˈmeʒərz/",
        "(cụm từ cố định) thực hiện các biện pháp giải quyết vấn đề",
        "Municipal authorities have taken strict measures to reduce industrial noise at night.",
        "Chính quyền thành phố đã thực hiện các biện pháp nghiêm ngặt nhằm giảm tiếng ồn công nghiệp vào ban đêm.",
        ["thpt-quoc-gia", "collocations"]
    ),
    make_card(
        "take notice of", "/teɪk ˈnoʊtɪs əv/",
        "(cụm từ cố định) chú ý, lưu tâm đến điều gì",
        "International art collectors began to take notice of the young sculptor's work.",
        "Các nhà sưu tập nghệ thuật quốc tế bắt đầu chú ý đến tác phẩm của nhà điêu khắc trẻ.",
        ["thpt-quoc-gia", "collocations"]
    ),
    make_card(
        "take charge of", "/teɪk tʃɑːrdʒ əv/",
        "(cụm từ cố định) đảm nhận trách nhiệm điều hành, nắm quyền phụ trách",
        "She was promoted to take charge of the company's Southeast Asian operations.",
        "Cô ấy đã được thăng chức để nắm quyền phụ trách hoạt động của công ty tại khu vực Đông Nam Á.",
        ["thpt-quoc-gia", "collocations"]
    ),
    make_card(
        "do harm to", "/duː hɑːrm tuː/",
        "(cụm từ cố định) gây tổn hại cho ai hoặc cái gì",
        "Excessive use of chemical fertilizers can do permanent harm to soil fertility.",
        "Sử dụng quá mức phân bón hóa học có thể gây tổn hại lâu dài cho độ phì nhiêu của đất.",
        ["thpt-quoc-gia", "collocations"]
    ),
    make_card(
        "do wonders for", "/duː ˈwʌndərz fɔːr/",
        "(cụm từ cố định) mang lại tác dụng kỳ diệu, cải thiện tuyệt vời cho",
        "A week of hiking in the fresh mountain air did wonders for his morale.",
        "Một tuần đi bộ đường dài trong bầu không khí miền núi trong lành đã mang lại tác dụng tuyệt vời cho tinh thần của anh.",
        ["thpt-quoc-gia", "collocations"]
    ),
    make_card(
        "do justice to", "/duː ˈdʒʌstɪs tuː/",
        "(cụm từ cố định) thể hiện hết vẻ đẹp hoặc giá trị thực sự của ai/cái gì",
        "No photograph can truly do justice to the grandeur of Phong Nha Cave.",
        "Không bức ảnh nào có thể lột tả hết vẻ hùng vĩ thực sự của động Phong Nha.",
        ["thpt-quoc-gia", "collocations"]
    ),
    make_card(
        "do a favor", "/duː ə ˈfeɪvər/",
        "(cụm từ cố định) giúp đỡ ai đó một việc",
        "Could you do me a favor and proofread my scholarship application essay?",
        "Bạn có thể giúp mình một việc là đọc soát lỗi bài luận xin học bổng của mình được không?",
        ["thpt-quoc-gia", "collocations"]
    ),
    make_card(
        "do research", "/duː rɪˈsɜːrtʃ/",
        "(cụm từ cố định) tiến hành nghiên cứu khoa học / tìm hiểu chuyên sâu",
        "She spent the summer at a marine station to do research on sea turtle migration.",
        "Cô ấy đã dành mùa hè tại một trạm sinh vật biển để thực hiện nghiên cứu về sự di cư của rùa biển.",
        ["thpt-quoc-gia", "collocations"]
    ),
    make_card(
        "do damage to", "/duː ˈdæmɪdʒ tuː/",
        "(cụm từ cố định) gây thiệt hại, tàn phá cái gì",
        "The unseasonable frost did severe damage to the blooming coffee plantations.",
        "Đợt sương giá trái mùa đã gây thiệt hại nặng nề cho những đồn điền cà phê đang kỳ nở hoa.",
        ["thpt-quoc-gia", "collocations"]
    ),
    make_card(
        "have an impact on", "/hæv ən ˈɪmpækt ɑːn/",
        "(cụm từ cố định) có tác động, ảnh hưởng lên",
        "Early reading habits have a lasting impact on a child's vocabulary development.",
        "Thói quen đọc sách từ sớm có tác động lâu dài đến sự phát triển vốn từ vựng của trẻ.",
        ["thpt-quoc-gia", "collocations"]
    ),
    make_card(
        "have access to", "/hæv ˈækses tuː/",
        "(cụm từ cố định) có quyền hoặc cơ hội tiếp cận, sử dụng cái gì",
        "Every student in the district now has free access to the digital textbook library.",
        "Mọi học sinh trong quận hiện đều có quyền truy cập miễn phí vào thư viện sách giáo khoa điện tử.",
        ["thpt-quoc-gia", "collocations"]
    ),
    make_card(
        "have a knack for", "/hæv ə næk fɔːr/",
        "(cụm từ cố định) có năng khiếu bẩm sinh, có biệt tài làm việc gì khéo léo",
        "Our teacher has a remarkable knack for explaining complex physics concepts with simple analogies.",
        "Thầy giáo của chúng tôi có biệt tài giải thích các khái niệm vật lý phức tạp bằng những ví dụ so sánh đơn giản.",
        ["thpt-quoc-gia", "collocations"]
    ),
    make_card(
        "have no intention of", "/hæv noʊ ɪnˈtenʃn əv/",
        "(cụm từ cố định) hoàn toàn không có ý định làm gì (theo sau bởi V-ing)",
        "The historic theater has no intention of replacing its live orchestra with recorded tracks.",
        "Nhà hát lịch sử này hoàn toàn không có ý định thay thế dàn nhạc sống của mình bằng nhạc thu sẵn.",
        ["thpt-quoc-gia", "collocations"]
    ),
    make_card(
        "have a say in", "/hæv ə seɪ ɪn/",
        "(cụm từ cố định) có tiếng nói, có quyền tham gia đóng góp quyết định vào việc gì",
        "Local residents should have a say in how municipal park funds are allocated.",
        "Cư dân địa phương cần có tiếng nói trong việc phân bổ quỹ công viên của thành phố.",
        ["thpt-quoc-gia", "collocations"]
    ),
    make_card(
        "have difficulty in", "/hæv ˈdɪfɪkəlti ɪn/",
        "(cụm từ cố định) gặp khó khăn trong việc làm gì",
        "First-year international students sometimes have difficulty in adjusting to academic writing styles.",
        "Du học sinh năm nhất đôi khi gặp khó khăn trong việc thích nghi với văn phong học thuật.",
        ["thpt-quoc-gia", "collocations"]
    ),
    make_card(
        "take a toll on", "/teɪk ə toʊl ɑːn/",
        "(cụm từ cố định) gây ảnh hưởng xấu, bào mòn dần (sức khỏe, tinh thần)",
        "Years of working irregular night shifts began to take a heavy toll on his health.",
        "Nhiều năm làm ca đêm thất thường bắt đầu gây tổn hại nặng nề đến sức khỏe của anh ấy.",
        ["thpt-quoc-gia", "collocations"]
    ),
    make_card(
        "make headway", "/meɪk ˈhedweɪ/",
        "(cụm từ cố định) đạt được tiến triển, có bước tiến bộ (trong một việc khó khăn)",
        "Researchers are finally making steady headway in developing a universal flu vaccine.",
        "Các nhà nghiên cứu cuối cùng đang đạt được bước tiến vững chắc trong việc phát triển vắc-xin cúm phổ quát.",
        ["thpt-quoc-gia", "collocations"]
    ),

    # Subtopic 3: Collocations học thuật & Đời sống xã hội (30 cards)
    make_card(
        "pay attention to", "/peɪ əˈtenʃn tuː/",
        "(cụm từ cố định) chú ý, tập trung lưu tâm vào",
        "Chemists must pay close attention to temperature changes during the reaction.",
        "Các nhà hóa học phải đặc biệt chú ý đến sự thay đổi nhiệt độ trong suốt phản ứng.",
        ["thpt-quoc-gia", "collocations", "academic"]
    ),
    make_card(
        "pay tribute to", "/peɪ ˈtrɪbjuːt tuː/",
        "(cụm từ cố định) bày tỏ lòng kính trọng, tôn vinh công lao của ai",
        "The documentary pays tribute to the unsung nurses who served on the front lines.",
        "Bộ phim tài liệu tôn vinh những người điều dưỡng thầm lặng đã phục vụ nơi tuyến đầu.",
        ["thpt-quoc-gia", "collocations", "academic"]
    ),
    make_card(
        "pay a compliment", "/peɪ ə ˈkɑːmplɪmənt/",
        "(cụm từ cố định) dành lời khen ngợi cho ai",
        "The visiting chef paid a sincere compliment to the apprentice on the delicate sauce.",
        "Vị đầu bếp khách mời đã dành lời khen chân thành cho người học việc về món nước sốt tinh tế.",
        ["thpt-quoc-gia", "collocations", "academic"]
    ),
    make_card(
        "catch sight of", "/kætʃ saɪt əv/",
        "(cụm từ cố định) thoáng nhìn thấy, bắt gặp hình bóng của",
        "Through the binoculars, we caught sight of a rare snow leopard on the rocky ridge.",
        "Qua ống nhòm, chúng tôi thoáng nhìn thấy một con báo tuyết quý hiếm trên sống núi đá.",
        ["thpt-quoc-gia", "collocations", "academic"]
    ),
    make_card(
        "catch a glimpse of", "/kætʃ ə ɡlɪmps əv/",
        "(cụm từ cố định) nhìn thoáng qua trong chốc lát",
        "Commuters caught a glimpse of the partial solar eclipse between parting clouds.",
        "Những người đi làm đã nhìn thoáng qua hiện tượng nhật thực một phần giữa những đám mây hé mở.",
        ["thpt-quoc-gia", "collocations", "academic"]
    ),
    make_card(
        "lose touch with", "/luːz tʌtʃ wɪð/",
        "(cụm từ cố định) mất liên lạc với ai; không còn nắm bắt được thực tế",
        "Even after moving abroad, she promised never to lose touch with her high school friends.",
        "Ngay cả sau khi chuyển ra nước ngoài, cô ấy hứa sẽ không bao giờ mất liên lạc với những người bạn cấp ba.",
        ["thpt-quoc-gia", "collocations", "academic"]
    ),
    make_card(
        "lose temper", "/luːz ˈtempər/",
        "(cụm từ cố định) mất bình tĩnh, nổi nóng",
        "A skilled customer service representative never loses their temper with frustrated callers.",
        "Một nhân viên chăm sóc khách hàng chuyên nghiệp không bao giờ nổi nóng với những người gọi điện đang bức xúc.",
        ["thpt-quoc-gia", "collocations", "academic"]
    ),
    make_card(
        "keep pace with", "/kiːp peɪs wɪð/",
        "(cụm từ cố định) sánh bước kịp, theo kịp đà phát triển của",
        "Environmental legislation must evolve quickly to keep pace with industrial growth.",
        "Luật bảo vệ môi trường phải phát triển nhanh chóng để theo kịp đà tăng trưởng công nghiệp.",
        ["thpt-quoc-gia", "collocations", "academic"]
    ),
    make_card(
        "keep a low profile", "/kiːp ə loʊ ˈproʊfaɪl/",
        "(cụm từ cố định) sống kín tiếng, tránh gây sự chú ý của công chúng",
        "Despite winning the prestigious literary prize, the author preferred to keep a low profile.",
        "Dù giành giải thưởng văn học danh giá, nhà văn vẫn thích giữ lối sống kín tiếng trước truyền thông.",
        ["thpt-quoc-gia", "collocations", "academic"]
    ),
    make_card(
        "break the ice", "/breɪk ðə aɪs/",
        "(cụm từ cố định) phá vỡ bầu không khí ngại ngùng ban đầu khi mới gặp gỡ",
        "The orientation leader organized a quick trivia game to break the ice among freshmen.",
        "Người hướng dẫn buổi định hướng đã tổ chức một trò chơi đố vui nhanh để xóa tan sự bỡ ngỡ giữa các tân sinh viên.",
        ["thpt-quoc-gia", "collocations", "academic"]
    ),
    make_card(
        "break the habit", "/breɪk ðə ˈhæbɪt/",
        "(cụm từ cố định) từ bỏ một thói quen xấu",
        "Replacing late-night scrolling with reading helped him break the habit of staying up late.",
        "Thay thế việc lướt điện thoại đêm khuya bằng đọc sách đã giúp anh từ bỏ thói quen thức khuya.",
        ["thpt-quoc-gia", "collocations", "academic"]
    ),
    make_card(
        "bear in mind", "/ber ɪn maɪnd/",
        "(cụm từ cố định) ghi nhớ, lưu tâm một điều quan trọng",
        "When interpreting historical census data, researchers must bear in mind potential recording biases.",
        "Khi phân tích dữ liệu điều tra dân số lịch sử, các nhà nghiên cứu phải lưu tâm đến những sai số ghi chép có thể xảy ra.",
        ["thpt-quoc-gia", "collocations", "academic"]
    ),
    make_card(
        "come to terms with", "/kʌm tuː tɜːrmz wɪð/",
        "(cụm từ cố định) học cách chấp nhận một thực tế đau buồn hoặc khó khăn",
        "After the knee injury, the gymnast gradually came to terms with transitioning into coaching.",
        "Sau chấn thương đầu gối, vận động viên thể dục dụng cụ dần chấp nhận việc chuyển sang công tác huấn luyện.",
        ["thpt-quoc-gia", "collocations", "academic"]
    ),
    make_card(
        "come to a standstill", "/kʌm tuː ə ˈstændstɪl/",
        "(cụm từ cố định) bị đình trệ hoàn toàn, dừng hẳn lại",
        "Highway traffic came to a complete standstill after the heavy snowstorm.",
        "Giao thông trên đường cao tốc đã tê liệt hoàn toàn sau trận bão tuyết lớn.",
        ["thpt-quoc-gia", "collocations", "academic"]
    ),
    make_card(
        "come into effect", "/kʌm ˈɪntuː ɪˈfekt/",
        "(cụm từ cố định) chính thức có hiệu lực thi hành (đạo luật, quy định)",
        "The new plastic bag ban will come into effect on the first day of January.",
        "Quy định cấm túi ni-lông mới sẽ chính thức có hiệu lực vào ngày mùng một tháng Giêng.",
        ["thpt-quoc-gia", "collocations", "academic"]
    ),
    make_card(
        "put an end to", "/pʊt ən end tuː/",
        "(cụm từ cố định) chấm dứt hoàn toàn một tình trạng tiêu cực",
        "Strict maritime patrols helped put an end to illegal fishing in the marine reserve.",
        "Các cuộc tuần tra biển nghiêm ngặt đã giúp chấm dứt nạn đánh bắt cá trái phép trong khu bảo tồn biển.",
        ["thpt-quoc-gia", "collocations", "academic"]
    ),
    make_card(
        "put pressure on", "/pʊt ˈpreʃər ɑːn/",
        "(cụm từ cố định) gây áp lực, tạo sức ép lên ai hoặc cái gì",
        "Rapid population growth puts immense pressure on municipal water and power supplies.",
        "Gia tăng dân số nhanh chóng gây áp lực khổng lồ lên nguồn cung cấp điện và nước của thành phố.",
        ["thpt-quoc-gia", "collocations", "academic"]
    ),
    make_card(
        "draw a conclusion", "/drɔː ə kənˈkluːʒn/",
        "(cụm từ cố định) rút ra kết luận (từ dữ liệu hoặc bằng chứng)",
        "Scientists cautioned against drawing a hasty conclusion from such a small sample size.",
        "Các nhà khoa học cảnh báo không nên rút ra kết luận vội vàng từ một cỡ mẫu quá nhỏ như vậy.",
        ["thpt-quoc-gia", "collocations", "academic"]
    ),
    make_card(
        "draw attention to", "/drɔː əˈtenʃn tuː/",
        "(cụm từ cố định) thu hút sự chú ý, hướng sự quan tâm của dư luận vào",
        "The photography exhibition drew public attention to the plight of migratory birds.",
        "Triển lãm nhiếp ảnh đã thu hút sự chú ý của công chúng vào tình cảnh hiểm nghèo của các loài chim di cư.",
        ["thpt-quoc-gia", "collocations", "academic"]
    ),
    make_card(
        "pose a threat to", "/poʊz ə θret tuː/",
        "(cụm từ cố định) đe dọa, tạo ra mối nguy hiểm đối với",
        "Invasive water hyacinths pose a serious threat to native freshwater fish.",
        "Loài lục bình ngoại lai xâm lấn gây ra mối đe dọa nghiêm trọng đối với các loài cá nước ngọt bản địa.",
        ["thpt-quoc-gia", "collocations", "academic"]
    ),
    make_card(
        "bridge the gap", "/brɪdʒ ðə ɡæp/",
        "(cụm từ cố định) thu hẹp khoảng cách (giữa các thế hệ, tầng lớp hoặc lý thuyết và thực hành)",
        "Apprenticeship programs help bridge the gap between classroom theory and industry practice.",
        "Các chương trình học nghề giúp thu hẹp khoảng cách giữa lý thuyết trên giảng đường và thực tiễn ngành nghề.",
        ["thpt-quoc-gia", "collocations", "academic"]
    ),
    make_card(
        "meet the demand", "/miːt ðə dɪˈmænd/",
        "(cụm từ cố định) đáp ứng nhu cầu",
        "Local solar panel factories expanded production to meet the rising demand for clean energy.",
        "Các nhà máy sản xuất tấm pin mặt trời trong nước đã mở rộng sản xuất để đáp ứng nhu cầu năng lượng sạch ngày càng tăng.",
        ["thpt-quoc-gia", "collocations", "academic"]
    ),
    make_card(
        "raise awareness of", "/reɪz əˈwernəs əv/",
        "(cụm từ cố định) nâng cao nhận thức của cộng đồng về",
        "Earth Hour was launched to raise global awareness of energy conservation.",
        "Giờ Trái Đất được phát động nhằm nâng cao nhận thức toàn cầu về tiết kiệm năng lượng.",
        ["thpt-quoc-gia", "collocations", "academic"]
    ),
    make_card(
        "set a precedent", "/set ə ˈpresɪdənt/",
        "(cụm từ cố định) tạo ra tiền lệ cho những trường hợp sau này",
        "The Supreme Court ruling set a landmark legal precedent for environmental liability.",
        "Phán quyết của Tòa án Tối cao đã tạo ra một tiền lệ pháp lý mang tính bước ngoặt về trách nhiệm môi trường.",
        ["thpt-quoc-gia", "collocations", "academic"]
    ),
    make_card(
        "strike a balance", "/straɪk ə ˈbæləns/",
        "(cụm từ cố định) tìm được sự cân bằng hài hòa giữa hai yếu tố",
        "Successful students learn to strike a healthy balance between rigorous study and rest.",
        "Những học sinh thành công đều học cách giữ sự cân bằng lành mạnh giữa việc học tập nghiêm túc và nghỉ ngơi.",
        ["thpt-quoc-gia", "collocations", "academic"]
    ),
    make_card(
        "shed light on", "/ʃed laɪt ɑːn/",
        "(cụm từ cố định) làm sáng tỏ, cung cấp thông tin giúp hiểu rõ hơn một bí ẩn",
        "Deep-sea submersibles have shed new light on hydrothermal vent ecosystems.",
        "Các tàu lặn biển sâu đã làm sáng tỏ thêm nhiều điều mới mẻ về hệ sinh thái miệng phun thủy nhiệt.",
        ["thpt-quoc-gia", "collocations", "academic"]
    ),
    make_card(
        "pave the way for", "/peɪv ðə weɪ fɔːr/",
        "(cụm từ cố định) mở đường, tạo tiền đề thuận lợi cho",
        "The discovery of penicillin paved the way for modern antibiotic medicine.",
        "Việc phát hiện ra penicillin đã mở đường cho nền y học kháng sinh hiện đại.",
        ["thpt-quoc-gia", "collocations", "academic"]
    ),
    make_card(
        "turn a blind eye to", "/tɜːrn ə blaɪnd aɪ tuː/",
        "(cụm từ cố định) nhắm mắt làm ngơ trước điều sai trái",
        "Inspectors vowed never to turn a blind eye to workplace safety violations.",
        "Các thanh tra viên cam kết không bao giờ nhắm mắt làm ngơ trước các vi phạm an toàn lao động.",
        ["thpt-quoc-gia", "collocations", "academic"]
    ),
    make_card(
        "turn a deaf ear to", "/tɜːrn ə def ɪr tuː/",
        "(cụm từ cố định) bỏ ngoài tai, phớt lờ lời khuyên hoặc lời phàn nàn",
        "The company went bankrupt because its directors turned a deaf ear to market warnings.",
        "Công ty đã phá sản vì ban giám đốc bỏ ngoài tai những lời cảnh báo từ thị trường.",
        ["thpt-quoc-gia", "collocations", "academic"]
    ),
    make_card(
        "jump to conclusions", "/dʒʌmp tuː kənˈkluːʒnz/",
        "(cụm từ cố định) vội vàng kết luận khi chưa tìm hiểu kỹ sự việc",
        "Wait until all witness statements are verified before you jump to conclusions.",
        "Hãy đợi cho đến khi mọi lời khai nhân chứng được xác minh trước khi bạn vội vàng đưa ra kết luận.",
        ["thpt-quoc-gia", "collocations", "academic"]
    ),

    # Subtopic 4: Cụm giới từ & Cấu trúc cố định ăn điểm 9+ (30 cards)
    make_card(
        "on the verge of", "/ɑːn ðə vɜːrdʒ əv/",
        "(cụm giới từ) trên bờ vực, sắp sửa xảy ra (thường dùng cho tuyệt chủng hoặc đột phá)",
        "Intensive breeding programs saved the California condor when it was on the verge of extinction.",
        "Các chương trình nhân giống tích cực đã cứu loài thần ưng California khi chúng đang trên bờ vực tuyệt chủng.",
        ["thpt-quoc-gia", "exam", "english"]
    ),
    make_card(
        "on the brink of", "/ɑːn ðə brɪŋk əv/",
        "(cụm giới từ) bên bờ vực của (khủng hoảng, sụp đổ, hoặc một khám phá lớn)",
        "Diplomatic mediation pulled the two neighboring countries back from the brink of conflict.",
        "Hoạt động trung gian ngoại giao đã kéo hai quốc gia láng giềng lùi lại khỏi bờ vực xung đột.",
        ["thpt-quoc-gia", "exam", "english"]
    ),
    make_card(
        "in the wake of", "/ɪn ðə weɪk əv/",
        "(cụm giới từ) ngay sau khi, như một hệ quả tiếp nối của (một biến cố lớn)",
        "Stricter building codes were enacted in the wake of the devastating earthquake.",
        "Các quy chuẩn xây dựng khắt khe hơn đã được ban hành ngay sau trận động đất tàn khốc.",
        ["thpt-quoc-gia", "exam", "english"]
    ),
    make_card(
        "at the expense of", "/æt ðə ɪkˈspens əv/",
        "(cụm giới từ) phải trả giá bằng, gây thiệt hại cho cái gì khác",
        "Pursuing rapid economic growth should never come at the expense of public health.",
        "Theo đuổi tăng trưởng kinh tế nhanh chóng không bao giờ được đánh đổi bằng sức khỏe cộng đồng.",
        ["thpt-quoc-gia", "exam", "english"]
    ),
    make_card(
        "for the sake of", "/fɔːr ðə seɪk əv/",
        "(cụm giới từ) vì lợi ích của, vì mục đích gì",
        "They agreed to settle the dispute amicably for the sake of long-term cooperation.",
        "Họ đồng ý giải quyết tranh chấp một cách êm đẹp vì lợi ích của sự hợp tác lâu dài.",
        ["thpt-quoc-gia", "exam", "english"]
    ),
    make_card(
        "by means of", "/baɪ miːnz əv/",
        "(cụm giới từ) bằng phương tiện, bằng cách thức",
        "Heavy stone blocks were lifted to the top of the cliff by means of wooden pulleys.",
        "Những khối đá nặng được nâng lên đỉnh vách núi bằng hệ thống ròng rọc gỗ.",
        ["thpt-quoc-gia", "exam", "english"]
    ),
    make_card(
        "in terms of", "/ɪn tɜːrmz əv/",
        "(cụm giới từ) xét về mặt, về phương diện",
        "High-speed rail is far superior to short-haul flights in terms of energy efficiency.",
        "Đường sắt cao tốc vượt trội hơn hẳn các chuyến bay chặng ngắn xét về mặt hiệu quả năng lượng.",
        ["thpt-quoc-gia", "exam", "english"]
    ),
    make_card(
        "with a view to", "/wɪð ə vjuː tuː/",
        "(cụm giới từ) với mục đích, nhằm hướng tới việc (theo sau bởi V-ing)",
        "The municipality acquired the old factory site with a view to building a public park.",
        "Chính quyền thành phố đã mua lại khu đất nhà máy cũ với mục đích xây dựng một công viên công cộng.",
        ["thpt-quoc-gia", "exam", "english"]
    ),
    make_card(
        "in accordance with", "/ɪn əˈkɔːrdns wɪð/",
        "(cụm giới từ) tuân thủ theo, chiếu theo (quy định, pháp luật)",
        "All laboratory waste must be disposed of in accordance with national safety regulations.",
        "Tất cả chất thải phòng thí nghiệm phải được xử lý đúng theo các quy định an toàn quốc gia.",
        ["thpt-quoc-gia", "exam", "english"]
    ),
    make_card(
        "in compliance with", "/ɪn kəmˈplaɪəns wɪð/",
        "(cụm giới từ) tuân thủ nghiêm ngặt theo tiêu chuẩn hoặc luật định",
        "The food processing plant operates in full compliance with international hygiene standards.",
        "Nhà máy chế biến thực phẩm vận hành tuân thủ đầy đủ các tiêu chuẩn vệ sinh quốc tế.",
        ["thpt-quoc-gia", "exam", "english"]
    ),
    make_card(
        "on behalf of", "/ɑːn bɪˈhæf əv/",
        "(cụm giới từ) thay mặt cho, đại diện cho ai",
        "The team captain accepted the sportsmanship award on behalf of all the players.",
        "Đội trưởng đã nhận giải thưởng tinh thần thể thao cao thượng thay mặt cho toàn thể các cầu thủ.",
        ["thpt-quoc-gia", "exam", "english"]
    ),
    make_card(
        "in favor of", "/ɪn ˈfeɪvər əv/",
        "(cụm giới từ) ủng hộ, tán thành; nghiêng về phương án nào hơn",
        "A vast majority of citizens voted in favor of expanding the metro network.",
        "Đa số áp đảo người dân đã bỏ phiếu ủng hộ việc mở rộng mạng lưới tàu điện ngầm.",
        ["thpt-quoc-gia", "exam", "english"]
    ),
    make_card(
        "in charge of", "/ɪn tʃɑːrdʒ əv/",
        "(cụm giới từ) chịu trách nhiệm quản lý, phụ trách cái gì",
        "Dr. Nguyen is in charge of coordinating the hospital's emergency response team.",
        "Bác sĩ Nguyễn là người phụ trách điều phối đội phản ứng cấp cứu của bệnh viện.",
        ["thpt-quoc-gia", "exam", "english"]
    ),
    make_card(
        "in vain", "/ɪn veɪn/",
        "(cụm giới từ) vô ích, uổng công, không đạt kết quả",
        "Rescue workers searched for hours, and thankfully their efforts were not in vain.",
        "Nhân viên cứu hộ đã tìm kiếm suốt nhiều giờ đồng hồ, và thật may mắn nỗ lực của họ đã không uổng công.",
        ["thpt-quoc-gia", "exam", "english"]
    ),
    make_card(
        "at stake", "/æt steɪk/",
        "(cụm giới từ) đang lâm nguy, đang bị đe dọa mất mát (sinh mạng, uy tín, tương lai)",
        "With thousands of coastal livelihoods at stake, restoring the mangrove forest is urgent.",
        "Khi sinh kế của hàng nghìn hộ dân ven biển đang bị đe dọa, việc khôi phục rừng ngập mặn là vô cùng cấp bách.",
        ["thpt-quoc-gia", "exam", "english"]
    ),
    make_card(
        "out of the question", "/aʊt əv ðə ˈkwestʃən/",
        "(cụm giới từ) hoàn toàn không thể được, không bàn tới vì bất khả thi",
        "Climbing the peak without oxygen tanks in midwinter is completely out of the question.",
        "Leo lên đỉnh núi mà không có bình dưỡng khí vào giữa mùa đông là điều hoàn toàn bất khả thi.",
        ["thpt-quoc-gia", "exam", "english"]
    ),
    make_card(
        "beyond the shadow of a doubt", "/bɪˈjɑːnd ðə ˈʃædoʊ əv ə daʊt/",
        "(cụm giới từ) hoàn toàn chắc chắn, không còn chút nghi ngờ nào",
        "DNA fingerprinting proved beyond the shadow of a doubt that the painting was authentic.",
        "Kỹ thuật phân tích ADN đã chứng minh hoàn toàn chắc chắn rằng bức tranh là tác phẩm thật.",
        ["thpt-quoc-gia", "exam", "english"]
    ),
    make_card(
        "by leaps and bounds", "/baɪ liːps ænd baʊndz/",
        "(cụm giới từ) tiến bộ vượt bậc, phát triển nhảy vọt nhanh chóng",
        "After spending a semester in Kyoto, her Japanese proficiency improved by leaps and bounds.",
        "Sau một học kỳ sống tại Kyoto, trình độ tiếng Nhật của cô ấy đã tiến bộ vượt bậc.",
        ["thpt-quoc-gia", "exam", "english"]
    ),
    make_card(
        "under no circumstances", "/ˈʌndər noʊ ˈsɜːrkəmstænsɪz/",
        "(cụm giới từ) dù trong bất kỳ hoàn cảnh nào cũng tuyệt đối không (đứng đầu câu dùng đảo ngữ)",
        "Under no circumstances should laboratory chemicals be poured down the regular sink.",
        "Dù trong bất kỳ hoàn cảnh nào cũng tuyệt đối không được đổ hóa chất phòng thí nghiệm xuống bồn rửa thông thường.",
        ["thpt-quoc-gia", "exam", "english"]
    ),
    make_card(
        "on no account", "/ɑːn noʊ əˈkaʊnt/",
        "(cụm giới từ) tuyệt đối không vì bất cứ lý do gì (đứng đầu câu dùng đảo ngữ)",
        "On no account must confidential patient records be shared without written authorization.",
        "Tuyệt đối không vì bất cứ lý do gì mà hồ sơ bảo mật của bệnh nhân được chia sẻ khi chưa có giấy phép.",
        ["thpt-quoc-gia", "exam", "english"]
    ),
    make_card(
        "to a great extent", "/tuː ə ɡreɪt ɪkˈstent/",
        "(cụm giới từ) ở một mức độ rất lớn, phần lớn",
        "Crop yields in the region depend to a great extent on the timing of the monsoon rains.",
        "Năng suất cây trồng trong vùng phụ thuộc phần lớn vào thời điểm xuất hiện mưa gió mùa.",
        ["thpt-quoc-gia", "exam", "english"]
    ),
    make_card(
        "in the long run", "/ɪn ðə lɔːŋ rʌn/",
        "(cụm giới từ) về lâu về dài, trong dài hạn",
        "Installing double-glazed windows is costly upfront, but it saves money in the long run.",
        "Lắp đặt cửa sổ kính hai lớp tốn kém lúc đầu, nhưng về lâu dài lại giúp tiết kiệm chi phí.",
        ["thpt-quoc-gia", "exam", "english"]
    ),
    make_card(
        "at short notice", "/æt ʃɔːrt ˈnoʊtɪs/",
        "(cụm giới từ) được báo gấp, có rất ít thời gian chuẩn bị trước",
        "The substitute pianist performed brilliantly despite being called in at short notice.",
        "Nghệ sĩ dương cầm thay thế đã biểu diễn xuất sắc dù được mời gấp sát giờ.",
        ["thpt-quoc-gia", "exam", "english"]
    ),
    make_card(
        "for good", "/fɔːr ɡʊd/",
        "(cụm giới từ) mãi mãi, vĩnh viễn",
        "After thirty years of working in the metropolis, they returned to their hometown for good.",
        "Sau ba mươi năm làm việc nơi đô thị lớn, họ đã trở về quê hương sinh sống hẳn.",
        ["thpt-quoc-gia", "exam", "english"]
    ),
    make_card(
        "by heart", "/baɪ hɑːrt/",
        "(cụm giới từ) thuộc lòng",
        "Every actor in the troupe knew the entire Shakespearean play by heart.",
        "Mỗi diễn viên trong đoàn kịch đều thuộc lòng toàn bộ vở kịch của Shakespeare.",
        ["thpt-quoc-gia", "exam", "english"]
    ),
    make_card(
        "on average", "/ɑːn ˈævərɪdʒ/",
        "(cụm giới từ) tính trung bình",
        "Bilingual children, on average, demonstrate stronger executive control in switching tasks.",
        "Trẻ em song ngữ, tính trung bình, thể hiện khả năng kiểm soát điều hành tốt hơn khi chuyển đổi tác vụ.",
        ["thpt-quoc-gia", "exam", "english"]
    ),
    make_card(
        "in retrospect", "/ɪn ˈretrəspekt/",
        "(cụm giới từ) khi nhìn lại quá khứ, lúc nghiệm lại",
        "In retrospect, delaying the product launch by a month allowed us to fix critical bugs.",
        "Khi nhìn lại, việc lùi ngày ra mắt sản phẩm một tháng đã giúp chúng tôi khắc phục các lỗi nghiêm trọng.",
        ["thpt-quoc-gia", "exam", "english"]
    ),
    make_card(
        "in jeopardy", "/ɪn ˈdʒepərdi/",
        "(cụm giới từ) lâm vào cảnh nguy hiểm, có nguy cơ thất bại hoặc tổn thất",
        "A sudden cut in research grants put the entire archaeological project in jeopardy.",
        "Việc cắt giảm đột ngột nguồn tài trợ nghiên cứu đã đẩy toàn bộ dự án khảo cổ vào nguy cơ đình trệ.",
        ["thpt-quoc-gia", "exam", "english"]
    ),
    make_card(
        "at a loss for words", "/æt ə lɔːs fɔːr wɜːrdz/",
        "(cụm giới từ) nghẹn lời, không biết phải nói gì (vì quá xúc động hoặc bất ngờ)",
        "Deeply moved by the surprise scholarship award, she was momentarily at a loss for words.",
        "Quá xúc động trước suất học bổng bất ngờ, cô ấy đã nghẹn lời trong giây lát.",
        ["thpt-quoc-gia", "exam", "english"]
    ),
    make_card(
        "part and parcel of", "/pɑːrt ænd ˈpɑːrsl əv/",
        "(cụm từ cố định) là một phần thiết yếu không thể tách rời của",
        "Constructive peer review is part and parcel of rigorous academic publishing.",
        "Bình duyệt mang tính xây dựng là một phần thiết yếu không thể tách rời của xuất bản học thuật nghiêm túc.",
        ["thpt-quoc-gia", "exam", "english"]
    ),
]


def main():
    os.makedirs(TMP_DIR, exist_ok=True)
    os.makedirs(COVERS_DIR, exist_ok=True)

    # Load existing registry words
    if not os.path.exists(REGISTRY_PATH):
        print(f"[!] ERROR: Registry not found at {REGISTRY_PATH}")
        sys.exit(1)

    with open(REGISTRY_PATH, "r", encoding="utf-8") as f:
        registry = json.load(f)

    existing_en_words = {
        w.strip().lower()
        for w in registry.get("vocabulary_index", {}).get("en", {}).keys()
        if w.strip()
    }
    print(f"[*] Loaded {len(existing_en_words)} existing English words from deck-registry.json")

    # Normalize capitalization of any accidental uppercase first letters in DECK_02_CARDS
    for card in DECK_02_CARDS:
        if card["front"] == "Mechanization":
            card["front"] = "mechanization"

    decks_spec = [
        {
            "filename": "deck_01_toefl_ibt.json",
            "expected_count": 100,
            "multi_word_only": False,
            "deck": {
                "name": "Từ Vựng TOEFL iBT Cốt Lõi - Giảng Đường & Khoa Học Xã Hội",
                "description": "Chinh phục kỳ thi TOEFL iBT với 100 từ vựng học thuật trọng tâm thường xuất hiện trong các bài giảng đại học về Khảo cổ, Lịch sử, Tâm lý học và Đời sống giảng đường.",
                "source_language": "en",
                "target_language": "vi",
                "category": "toefl",
                "tags": ["toefl", "academic", "english", "campus", "social-science"],
                "subtopics": [
                    "Đời sống học vụ & Giảng đường",
                    "Khảo cổ học & Lịch sử cổ đại",
                    "Tâm lý học & Hành vi con người",
                    "Nghệ thuật, Văn học & Nhân chủng học",
                ],
                "image_path": os.path.join(COVERS_DIR, "toefl_ibt_campus_science.png"),
                "front_fields": ["word", "phonetic"],
                "back_fields": ["meaning", "example"],
                "cards": DECK_01_CARDS,
            },
        },
        {
            "filename": "deck_02_ielts_tech_urban.json",
            "expected_count": 100,
            "multi_word_only": False,
            "deck": {
                "name": "Từ Vựng IELTS Academic Band 7.5+ - Công Nghệ, AI & Đô Thị Hóa",
                "description": "Tuyển tập 100 từ vựng và cụm từ học thuật C1/C2 đắt giá chủ đề Trí tuệ nhân tạo, Kỷ nguyên số và Quy hoạch đô thị, giúp nâng tầm điểm số IELTS Writing Task 2 và Speaking Part 3.",
                "source_language": "en",
                "target_language": "vi",
                "category": "ielts",
                "tags": ["ielts", "academic", "technology", "urbanization", "english"],
                "subtopics": [
                    "Trí tuệ nhân tạo & Tự động hóa",
                    "Quy hoạch đô thị & Hạ tầng thông minh",
                    "An ninh mạng & Quyền riêng tư số",
                    "Chuyển đổi số & Tương lai việc làm",
                ],
                "image_path": os.path.join(COVERS_DIR, "ielts_tech_ai_urban.png"),
                "front_fields": ["word", "phonetic"],
                "back_fields": ["meaning", "example"],
                "cards": DECK_02_CARDS,
            },
        },
        {
            "filename": "deck_03_ielts_health_psych.json",
            "expected_count": 90,
            "multi_word_only": False,
            "deck": {
                "name": "Từ Vựng IELTS & Giao Tiếp Học Thuật - Y Tế, Tâm Lý & Sức Khỏe Cộng Đồng",
                "description": "Hệ thống 90 thuật ngữ và từ vựng học thuật chuyên sâu về Dịch tễ, Chăm sóc sức khỏe tinh thần, Dinh dưỡng và Chính sách y tế công cộng dành cho bài thi IELTS và đọc hiểu y sinh.",
                "source_language": "en",
                "target_language": "vi",
                "category": "ielts",
                "tags": ["ielts", "health", "psychology", "medicine", "academic"],
                "subtopics": [
                    "Dịch tễ học & Phòng ngừa bệnh tật",
                    "Sức khỏe tinh thần & Tâm lý trị liệu",
                    "Dinh dưỡng, Trao đổi chất & Lối sống",
                    "Hệ thống & Chính sách y tế công cộng",
                ],
                "image_path": os.path.join(COVERS_DIR, "ielts_health_psychology.png"),
                "front_fields": ["word", "phonetic"],
                "back_fields": ["meaning", "example"],
                "cards": DECK_03_CARDS,
            },
        },
        {
            "filename": "deck_04_sat_verbal.json",
            "expected_count": 100,
            "multi_word_only": False,
            "deck": {
                "name": "Từ Vựng Digital SAT Verbal Trọng Tâm - Đọc Hiểu & Ngữ Cảnh Nâng Cao",
                "description": "Làm chủ 100 từ vựng học thuật sắc thái cao (Words in Context) thường gặp nhất trong đề thi Digital SAT Reading & Writing, giúp phân tích lập luận và văn bản nghị luận sắc bén.",
                "source_language": "en",
                "target_language": "vi",
                "category": "academic",
                "tags": ["sat", "digital-sat", "verbal", "academic", "reading"],
                "subtopics": [
                    "Từ vựng ngữ cảnh sắc thái cao (Words in Context)",
                    "Động từ phân tích & Phản biện học thuật",
                    "Tính từ miêu tả tính cách & Thái độ tác giả",
                    "Từ nối & Cấu trúc lập luận nâng cao",
                ],
                "image_path": os.path.join(COVERS_DIR, "digital_sat_verbal.png"),
                "front_fields": ["word", "phonetic"],
                "back_fields": ["meaning", "example"],
                "cards": DECK_04_CARDS,
            },
        },
        {
            "filename": "deck_05_thpt_phrasal_collocations.json",
            "expected_count": 120,
            "multi_word_only": True,
            "deck": {
                "name": "Cụm Động Từ & Collocations Chinh Phục Kỳ Thi THPT Quốc Gia (Mục Tiêu 9+)",
                "description": "Tổng hợp 120 Phrasal Verbs và Collocations cố định xuất hiện dày đặc trong các đề thi Tốt nghiệp THPT Quốc gia và Học sinh giỏi Tiếng Anh, chìa khóa lấy trọn điểm 9-10.",
                "source_language": "en",
                "target_language": "vi",
                "category": "academic",
                "tags": ["thpt-quoc-gia", "phrasal-verbs", "collocations", "exam", "english"],
                "subtopics": [
                    "Phrasal Verbs tần suất cao trong đề thi",
                    "Collocations cố định với Make, Take, Have, Do",
                    "Collocations học thuật & Đời sống xã hội",
                    "Cụm giới từ & Cấu trúc cố định ăn điểm 9+",
                ],
                "image_path": os.path.join(COVERS_DIR, "thpt_qg_phrasal_collocations.png"),
                "front_fields": ["word", "phonetic"],
                "back_fields": ["meaning", "example"],
                "cards": DECK_05_CARDS,
            },
        },
    ]

    seen_across_batch = {}
    errors = []

    for spec in decks_spec:
        fname = spec["filename"]
        deck = spec["deck"]
        cards = deck["cards"]
        expected = spec["expected_count"]

        if len(cards) != expected:
            errors.append(f"[{fname}] Expected {expected} cards, got {len(cards)}")

        for idx, c in enumerate(cards, 1):
            w_raw = c["front"].strip()
            w_key = w_raw.lower()

            if spec["multi_word_only"] and " " not in w_raw:
                errors.append(f"[{fname}] Card #{idx} '{w_raw}' is not a multi-word phrase")

            if w_key in existing_en_words:
                errors.append(f"[{fname}] Card #{idx} '{w_raw}' ALREADY EXISTS in deck-registry.json")

            if w_key in seen_across_batch:
                errors.append(
                    f"[{fname}] Card #{idx} '{w_raw}' DUPLICATES word in {seen_across_batch[w_key]}"
                )
            else:
                seen_across_batch[w_key] = fname

            if not c.get("front_phonetic") or not c.get("back") or not c.get("examples"):
                errors.append(f"[{fname}] Card #{idx} '{w_raw}' is missing required fields")

        out_path = os.path.join(TMP_DIR, fname)
        payload = {"decks": [deck]}
        with open(out_path, "w", encoding="utf-8") as f:
            json.dump(payload, f, ensure_ascii=False, indent=2)
        print(f"[+] Wrote {out_path} ({len(cards)} cards)")

    if errors:
        print("\n[!] VALIDATION ERRORS FOUND:")
        for err in errors:
            print("  -", err)
        sys.exit(1)

    print(
        f"\n[SUCCESS] All 5 decks generated and verified! Total unique new English cards: {len(seen_across_batch)} (0 duplicates with registry or across decks)."
    )


if __name__ == "__main__":
    main()
