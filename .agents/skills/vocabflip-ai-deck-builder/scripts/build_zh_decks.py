#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
build_zh_decks.py - Sinh 2 bộ thẻ tiếng Trung luyện thi HSK 3 và HSK 5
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
COVER_HSK3_SRC = r"C:\Users\XEON\.gemini\antigravity-cli\brain\d5e24303-0354-4d5e-a07f-51546191f34d\hsk3_standard_cover_1789821128570.jpg"
COVER_HSK5_SRC = r"C:\Users\XEON\.gemini\antigravity-cli\brain\d5e24303-0354-4d5e-a07f-51546191f34d\hsk5_advanced_cover_1789821152935.jpg"

COVER_HSK3_DST = os.path.join(COVERS_DIR, "hsk3_standard_core.jpg")
COVER_HSK5_DST = os.path.join(COVERS_DIR, "hsk5_high_score.jpg")

if os.path.exists(COVER_HSK3_SRC):
    shutil.copy2(COVER_HSK3_SRC, COVER_HSK3_DST)
if os.path.exists(COVER_HSK5_SRC):
    shutil.copy2(COVER_HSK5_SRC, COVER_HSK5_DST)

# -------------------------------------------------------------
# 1. DECK 1: HSK 3 - Giao Tiếp Trung Cấp & Luyện Thi HSKK
# -------------------------------------------------------------
hsk3_cards_raw = [
    ("选择", "xuǎnzé", "Lựa chọn / chọn lựa [Hán Việt: TUYỂN TRẠCH]", "面对人生的十字路口，我们要做出正确的选择。 (Đứng trước ngã rẽ cuộc đời, chúng ta phải đưa ra sự lựa chọn đúng đắn.)"),
    ("解决", "jiějué", "Giải quyết vấn đề [Hán Việt: GIẢI QUYẾT]", "大家一起努力，终于解决了这个难题。 (Mọi người cùng nỗ lực, cuối cùng đã giải quyết được bài toán hóc búa này.)"),
    ("愿意", "yuànyì", "Bằng lòng / sẵn lòng [Hán Việt: NGUYỆN Ý]", "你愿意跟我一起去北京旅游吗？ (Bạn có sẵn lòng cùng tôi đi du lịch Bắc Kinh không?)"),
    ("满意", "mǎnyì", "Hài lòng / vừa ý [Hán Việt: MÃN Ý]", "客户对我们的服务质量感到非常满意。 (Khách hàng cảm thấy vô cùng hài lòng với chất lượng dịch vụ của chúng tôi.)"),
    ("要求", "yāoqiú", "Yêu cầu / đòi hỏi [Hán Việt: YÊU CẦU]", "老板对每份报告的要求都很严格。 (Yêu cầu của sếp đối với mỗi bản báo cáo đều rất khắt khe.)"),
    ("水平", "shuǐpíng", "Trình độ / đẳng cấp [Hán Việt: THỦY BÌNH]", "通过刻苦学习，她的汉语水平提高得很快。 (Nhờ học tập chăm chỉ, trình độ tiếng Hán của cô ấy tiến bộ rất nhanh.)"),
    ("影响", "yǐngxiǎng", "Ảnh hưởng / tác động [Hán Việt: ẢNH HƯỞNG]", "环境对一个人的成长有很大的影响。 (Môi trường sống có ảnh hưởng rất lớn đối với sự trưởng thành của một con người.)"),
    ("照顾", "zhàogù", "Chăm sóc / trông nom [Hán Việt: CHIẾU CỐ]", "生病的时候，室友一直在细心照顾我。 (Lúc tôi bị ốm, bạn cùng phòng đã luôn chăm sóc tôi tận tình.)"),
    ("不但", "búdàn", "Không những / không chỉ [Hán Việt: BẤT ĐÃN]", "他不但会说英语，而且汉语说得特别流利。 (Anh ấy không những biết nói tiếng Anh mà còn nói tiếng Trung rất lưu loát.)"),
    ("突然", "tūrán", "Đột nhiên / bất ngờ [Hán Việt: ĐỘT NHIÊN]", "刚才还是大晴天，突然下起大雨来了。 (Vừa nãy trời còn nắng to, đột nhiên lại đổ mưa rào.)"),
    ("习惯", "xíguàn", "Thói quen / tập quán [Hán Việt: TẬP QUÁN]", "早睡早起是一个非常有益健康的好习惯。 (Ngủ sớm dậy sớm là một thói quen tốt rất có lợi cho sức khỏe.)"),
    ("奇怪", "qíguài", "Kỳ lạ / kỳ quặc [Hán Việt: KỲ QUÁI]", "今天的天气真奇怪，一会儿冷一会儿热。 (Thời tiết hôm nay thật kỳ lạ, lúc thì lạnh lúc thì nóng.)"),
    ("几乎", "jīhū", "Hầu như / gần như [Hán Việt: KI CƠ]", "经过半年的训练，他几乎掌握了全部技巧。 (Sau nửa năm luyện tập, anh ấy gần như đã nắm vững toàn bộ kỹ năng.)"),
    ("关系", "guānxi", "Mối quan hệ / can hệ [Hán Việt: QUAN HỆ]", "我们两家是多年的好邻居，关系特别好。 (Hai nhà chúng tôi là láng giềng tốt nhiều năm, mối quan hệ đặc biệt gắn bó.)"),
    ("清楚", "qīngchu", "Rõ ràng / minh bạch [Hán Việt: THANH SỞ]", "老师讲得很清楚，大家都听懂了。 (Thầy giáo giảng bài rất rõ ràng, tất cả mọi người đều đã hiểu.)"),
    ("检查", "jiǎnchá", "Kiểm tra / xem xét [Hán Việt: KIỂM TRA]", "交卷之前，请大家仔细检查一遍名字和学号。 (Trước khi nộp bài thi, xin các bạn hãy kiểm tra kỹ tên và mã số học sinh.)"),
    ("方便", "fāngbiàn", "Tiện lợi / thuận tiện [Hán Việt: PHƯƠNG TIỆN]", "住在这儿交通很方便，旁边就是地铁站。 (Sống ở đây giao thông rất thuận tiện, ngay bên cạnh là ga tàu điện ngầm.)"),
    ("认真", "rènzhēn", "Nghiêm túc / chăm chỉ [Hán Việt: NHẬN CHÂN]", "只有认真对待每一次考试，才能取得好成绩。 (Chỉ khi nghiêm túc với mỗi kỳ thi mới có thể đạt thành tích tốt.)"),
    ("历史", "lìshǐ", "Lịch sử [Hán Việt: LỊCH SỬ]", "越南和中国都有着悠久灿烂的历史。 (Việt Nam và Trung Quốc đều có bề dày lịch sử rực rỡ và lâu đời.)"),
    ("文化", "wénhuà", "Văn hóa [Hán Việt: VĂN HÓA]", "了解一个国家的饮食有助于理解其文化。 (Tìm hiểu ẩm thực của một quốc gia giúp ta hiểu rõ hơn về văn hóa nước đó.)"),
    ("环境", "huánjìng", "Môi trường sống xung quanh [Hán Việt: HOÀN CẢNH]", "保护自然环境是全人类共同的责任。 (Bảo vệ môi trường tự nhiên là trách nhiệm chung của toàn nhân loại.)"),
    ("机会", "jīhuì", "Cơ hội / thời cơ [Hán Việt: KI HỘI]", "留学中国是一个开阔眼界的好机会。 (Du học Trung Quốc là một cơ hội tốt để mở mang tầm mắt.)"),
    ("健康", "jiànkāng", "Sức khỏe / khỏe mạnh [Hán Việt: KIỆN KHANG]", "身体健康是做任何事情的基础。 (Sức khỏe thể chất là nền tảng để làm bất kỳ công việc nào.)"),
    ("锻炼", "duànliàn", "Rèn luyện / tập thể dục [Hán Việt: ĐOÁN LUYỆN]", "爷爷每天早晨都会去公园跑步锻炼身体。 (Mỗi buổi sáng ông nội đều đến công viên chạy bộ rèn luyện sức khỏe.)"),
    ("简单", "jiǎndān", "Đơn giản / giản dị [Hán Việt: GIẢN ĐƠN]", "这道数学题看似简单，其实暗藏玄机。 (Câu toán này nhìn bề ngoài có vẻ đơn giản nhưng thực ra lại ẩn chứa mẹo lừa.)"),
    ("必须", "bìxū", "Nhất định phải / bắt buộc [Hán Việt: TẤT TU]", "遵守交通规则是每个人都必须做到的事情。 (Tuân thủ luật giao thông là điều mà mỗi người đều bắt buộc phải làm được.)"),
    ("有名", "yǒumíng", "Nổi tiếng / có tiếng tăm [Hán Việt: HỮU DANH]", "这家饭馆以地道的北京烤鸭而闻名天下。 (Nhà hàng này nổi tiếng khắp nơi nhờ món vịt quay Bắc Kinh chuẩn vị.)"),
    ("比赛", "bǐsài", "Cuộc thi / trận đấu [Hán Việt: TỈ TÁI]", "明天的足球比赛一定非常激烈好看。 (Trận đấu bóng đá ngày mai nhất định sẽ rất kịch tính và hấp dẫn.)"),
    ("结束", "jiéshù", "Kết thúc / hoàn tất [Hán Việt: KẾT THÚC]", "会议预计在今天下午四点准时结束。 (Cuộc họp dự kiến sẽ kết thúc đúng bốn giờ chiều nay.)"),
    ("特别", "tèbié", "Đặc biệt / rất đỗi [Hán Việt: ĐẶC BIỆT]", "今天妈妈做了一桌特别丰盛的晚餐。 (Hôm nay mẹ đã nấu một bàn bữa tối đặc biệt thịnh soạn.)"),
    ("愿意", "yuànyì", "Bằng lòng / tự nguyện [Hán Việt: NGUYỆN Ý]", "如果遇到困难，我随时愿意提供帮助。 (Nếu bạn gặp khó khăn, tôi luôn sẵn lòng giúp đỡ bất cứ lúc nào.)"),
    ("相信", "xiāngxìn", "Tin tưởng / tin cậy [Hán Việt: TƯƠNG TÍN]", "我相信只要坚持不懈，就一定能实现梦想。 (Tôi tin rằng chỉ cần kiên trì bền bỉ thì nhất định sẽ thực hiện được ước mơ.)"),
    ("发现", "fāxiàn", "Phát hiện / nhận ra [Hán Việt: PHÁT HIỆN]", "科学家在深海中发现了全新的生物物种。 (Các nhà khoa học đã phát hiện ra các loài sinh vật hoàn toàn mới dưới đáy biển sâu.)"),
    ("重要", "zhòngyào", "Quan trọng / trọng yếu [Hán Việt: TRỌNG YẾU]", "按时完成作业对学生来说非常重要。 (Hoàn thành bài tập đúng hạn đối với học sinh là vô cùng quan trọng.)"),
    ("需要", "xūyào", "Cần / nhu cầu [Hán Việt: NHU YẾU]", "学好一门外语需要付出大量的耐心和时间。 (Học tốt một ngoại ngữ cần phải bỏ ra rất nhiều kiên nhẫn và thời gian.)"),
    ("努力", "nǔlì", "Nỗ lực / cố gắng [Hán Việt: NỖ LỰC]", "努力不会白费，总有一天会迎来丰收。 (Nỗ lực sẽ không uổng phí, chắc chắn một ngày nào đó sẽ đón nhận mùa quả ngọt.)"),
    ("祝贺", "zhùhè", "Chúc mừng / chúc tụng [Hán Việt: CHÚC HẠ]", "衷心祝贺你在汉语桥比赛中荣获一等奖！ (Thành tâm chúc mừng bạn đã đạt giải nhất trong cuộc thi Nhịp cầu Hán ngữ!)"),
    ("完成", "wánchéng", "Hoàn thành nhiệm vụ [Hán Việt: HOÀN THÀNH]", "团队提前两天顺利完成了软件开发任务。 (Cả nhóm đã hoàn thành xuất sắc nhiệm vụ phát triển phần mềm sớm trước hai ngày.)"),
    ("复习", "fùxí", "Ôn tập / ôn bài [Hán Việt: PHỤC TẬP]", "考试前三天，我一直在图书馆复习功课。 (Ba ngày trước kỳ thi, tôi liên tục ở trong thư viện ôn bài.)"),
    ("成绩", "chéngjì", "Thành tích / điểm số [Hán Việt: THÀNH TÍCH]", "她在这次汉语水平考试中取得了优秀的成绩。 (Cô ấy đã đạt được thành tích xuất sắc trong kỳ thi HSK lần này.)"),
    ("帮忙", "bāngmáng", "Giúp đỡ / tương trợ [Hán Việt: BANG MANG]", "你能帮我把这个沉重的箱子搬上楼吗？ (Bạn có thể giúp tôi khuân chiếc thùng nặng này lên lầu được không?)"),
    ("明白", "míngbai", "Hiểu rõ / thấu suốt [Hán Việt: MINH BẠCH]", "听完他的细致分析，我终于彻底明白了。 (Nghe xong phân tích chi tiết của anh ấy, cuối cùng tôi đã hoàn toàn hiểu ra.)"),
    ("着急", "zháojí", "Sốt ruột / lo lắng cuống cuồng [Hán Việt: TRƯỚC CẤP]", "找不到护照，他急得满头大汗。 (Không tìm thấy hộ chiếu, anh ấy sốt ruột đến toát mồ hôi hột.)"),
    ("客气", "kèqi", "Khách khí / lịch sự [Hán Việt: KHÁCH KHÍ]", "请随便坐，把这儿当成自己家，别客气。 (Xin mời ngồi tự nhiên, hãy coi đây như nhà mình, đừng khách khí.)"),
    ("参加", "cānjiā", "Tham gia / dự [Hán Việt: THAM GIA]", "今年夏天我报名参加了中华传统文化夏令营。 (Mùa hè năm nay tôi đã đăng ký tham gia trại hè văn hóa truyền thống Trung Hoa.)"),
    ("担心", "dānxīn", "Lo lắng / bất an [Hán Việt: ĐAM TÂM]", "妈妈总是担心一个人在外地上学的弟弟。 (Mẹ luôn lo lắng cho cậu em trai đang đi học một mình ở nơi đất khách.)"),
    ("欢迎", "huānyíng", "Hoan nghênh / chào đón [Hán Việt: HOAN NGHÊNH]", "热烈欢迎各位外国留学生来到我们大学深造。 (Nhiệt liệt chào đón các bạn du học sinh nước ngoài đến trường chúng tôi học tập.)"),
    ("打算", "dǎsuàn", "Dự định / tính toán [Hán Việt: ĐẢ TOÁN]", "暑假你打算去哪儿旅游放松一下呢？ (Kỳ nghỉ hè bạn có dự định đi đâu du lịch thư giãn một chút không?)"),
    ("提高", "tígāo", "Nâng cao / cải thiện [Hán Việt: ĐỀ CAO]", "多听多练是提高汉语口语表达最快的方法。 (Nghe nhiều luyện nhiều là phương pháp nhanh nhất để nâng cao khẩu ngữ tiếng Trung.)"),
    ("选择题", "xuǎnzétí", "Câu hỏi trắc nghiệm [Hán Việt: TUYỂN TRẠCH ĐỀ]", "这次HSK 3考试听力部分全部是选择题。 (Phần thi nghe của kỳ thi HSK 3 lần này toàn bộ là câu hỏi trắc nghiệm.)")
]

deck_hsk3 = {
    "name": "Từ Vựng HSK 3 Chuẩn - Giao Tiếp & Luyện Thi HSKK",
    "description": "50 từ vựng cốt lõi HSK 3 và mẫu câu hội thoại thường gặp nhất, điểm tựa vững chắc để vượt qua kỳ thi HSK 3 và bài thi khẩu ngữ HSKK Sơ cấp.",
    "source_language": "zh",
    "target_language": "vi",
    "category": "hsk_3",
    "tags": ["hsk", "hsk3", "chinese", "intermediate", "pinyin"],
    "image_path": COVER_HSK3_DST if os.path.exists(COVER_HSK3_DST) else None,
    "front_fields": ["word", "phonetic"],
    "back_fields": ["meaning", "example"],
    "cards": []
}

for front, phonetic, back, ex in hsk3_cards_raw:
    deck_hsk3["cards"].append({
        "front": front,
        "front_phonetic": phonetic,
        "back": back,
        "examples": [ex],
        "tags": ["hsk", "hsk3"]
    })

# -------------------------------------------------------------
# 2. DECK 2: HSK 5 - Chinh Phục Điểm Cao (Xã Hội & Kinh Tế)
# -------------------------------------------------------------
hsk5_cards_raw = [
    ("趋势", "qūshì", "Xu thế / chiều hướng phát triển [Hán Việt: XU THẾ]", "全球绿色低碳经济正在成为未来产业发展的必然趋势。 (Kinh tế xanh ít carbon toàn cầu đang trở thành xu thế tất yếu của phát triển công nghiệp tương lai.)"),
    ("促进", "cùjìn", "Thúc đẩy / xúc tiến quan hệ [Hán Việt: XÚC TIẾN]", "双方经贸合作有力地促进了两国人民的友谊。 (Hợp tác kinh tế thương mại song phương đã thúc đẩy mạnh mẽ tình hữu nghị giữa nhân dân hai nước.)"),
    ("核心", "héxīn", "Hạt nhân / trọng tâm cốt lõi [Hán Việt: HẠCH TÂM]", "自主创新是提升企业核心竞争力的关键所在。 (Tự chủ đổi mới sáng tạo là mấu chốt để nâng cao năng lực cạnh tranh cốt lõi của doanh nghiệp.)"),
    ("资源", "zīyuán", "Tài nguyên thiên nhiên / nguồn lực [Hán Việt: TƯ NGUYÊN]", "合理分配水资源对于干旱地区的农业至关重要。 (Phân bổ hợp lý nguồn tài nguyên nước có ý nghĩa sống còn đối với nông nghiệp vùng khô hạn.)"),
    ("措施", "cuòshī", "Biện pháp / giải pháp chính sách [Hán Việt: THỐ THI]", "政府紧急出台了一系列稳定物价的有力措施。 (Chính phủ đã khẩn cấp ban hành một loạt biện pháp mạnh mẽ nhằm bình ổn giá cả thị trường.)"),
    ("消费", "xiāofèi", "Tiêu dùng / chi tiêu mua sắm [Hán Việt: TIÊU PHÍ]", "随着收入增加，年轻人的消费观念发生了巨大变化。 (Cùng với sự gia tăng thu nhập, quan niệm tiêu dùng của giới trẻ đã có sự thay đổi to lớn.)"),
    ("规模", "guīmó", "Quy mô diện tích / tầm vóc [Hán Việt: QUY MÔ]", "这家高科技公司的生产规模在过去三年内扩大了一倍。 (Quy mô sản xuất của công ty công nghệ cao này đã tăng gấp đôi trong vòng ba năm qua.)"),
    ("挑战", "tiǎozhàn", "Thách thức / thử thách [Hán Việt: THIÊU CHIẾN]", "人口老龄化给社会养老医疗体系带来了前所未有的挑战。 (Già hóa dân số mang lại những thách thức chưa từng có cho hệ thống y tế dưỡng lão xã hội.)"),
    ("投资", "tóuzī", "Đầu tư tài chính [Hán Việt: ĐẦU TƯ]", "海外直接投资为当地创造了数以万计的就业岗位。 (Đầu tư trực tiếp nước ngoài đã tạo ra hàng vạn vị trí việc làm cho người dân địa phương.)"),
    ("价值", "jiàzhí", "Giá trị / ý nghĩa đích thực [Hán Việt: GIÁ TRỊ]", "阅读经典文学作品能帮助我们树立正确的人生价值观。 (Đọc các tác phẩm văn học kinh điển giúp chúng ta xây dựng hệ giá trị nhân sinh đúng đắn.)"),
    ("优势", "yōushì", "Ưu thế / điểm mạnh vượt trội [Hán Việt: ƯU THẾ]", "凭借雄厚的技术研发优势，该品牌迅速占领了海外市场。 (Nhờ vào ưu thế nghiên cứu phát triển công nghệ vượt trội, thương hiệu này nhanh chóng chiếm lĩnh thị trường nước ngoài.)"),
    ("协调", "xiétiáo", "Điều phối / phối hợp nhịp nhàng [Hán Việt: HIỆP ĐIỀU]", "跨国项目的成功取决于各部门之间的高效沟通与密切协调。 (Thành công của dự án đa quốc gia phụ thuộc vào sự giao tiếp hiệu quả và điều phối chặt chẽ giữa các bộ phận.)"),
    ("基础", "jīchǔ", "Nền tảng / cơ sở hạ tầng [Hán Việt: CƠ SỞ]", "完善的交通物流基础设施是现代工业腾飞的重要基石。 (Cơ sở hạ tầng giao thông vận tải hoàn thiện là nền tảng quan trọng cho công nghiệp hiện đại cất cánh.)"),
    ("策略", "cèlüè", "Chiến lược / đối sách tiếp thị [Hán Việt: SÁCH LƯỢC]", "企业根据最新的市场调研结果及时调整了营销策略。 (Doanh nghiệp đã kịp thời điều chỉnh chiến lược tiếp thị dựa trên kết quả khảo sát thị trường mới nhất.)"),
    ("保障", "bǎozhàng", "Đảm bảo / bảo hộ an sinh [Hán Việt: BẢO CHƯỚNG]", "健全的法律法规体系为知识产权提供了坚实的安全保障。 (Hệ thống luật pháp quy chuẩn hoàn thiện mang lại sự bảo đảm an toàn vững chắc cho quyền sở hữu trí tuệ.)"),
    ("待遇", "dàiyù", "Chế độ đãi ngộ / lương bổng phúc lợi [Hán Việt: ĐÃI NGỘ]", "公司为核心技术研发团队提供了极具竞争力的薪酬待遇。 (Công ty đã cung cấp chế độ đãi ngộ tiền lương vô cùng cạnh tranh cho đội ngũ nghiên cứu phát triển nòng cốt.)"),
    ("效率", "xiàolǜ", "Hiệu suất / năng suất lao động [Hán Việt: HIỆU SUẤT]", "自动化生产线的全面应用极大地提高了工厂的劳动效率。 (Ứng dụng toàn diện dây chuyền sản xuất tự động đã nâng cao đáng kể hiệu suất lao động của nhà máy.)"),
    ("比例", "bǐlì", "Tỷ lệ phần trăm [Hán Việt: TỈ LỆ]", "在研发经费支出中，高新技术项目的资金比例逐年攀升。 (Trong tổng chi tiêu nghiên cứu phát triển, tỷ lệ vốn cho các dự án công nghệ cao tăng đều qua từng năm.)"),
    ("潜力", "qiánlì", "Tiềm năng phát triển [Hán Việt: TIỀM LỰC]", "东南亚数字经济展现出极其巨大的发展潜力与生机。 (Kinh tế số khu vực Đông Nam Á đang thể hiện tiềm năng phát triển và sức sống vô cùng to lớn.)"),
    ("领域", "lǐngyù", "Lĩnh vực chuyên môn [Hán Việt: LĨNH VỰC]", "人工智能在医疗健康领域的深度应用取得了突破性进展。 (Ứng dụng sâu rộng của trí tuệ nhân tạo trong lĩnh vực y tế sức khỏe đã đạt được tiến triển đột phá.)"),
    ("结构", "jiégòu", "Cơ cấu / cấu trúc tổ chức [Hán Việt: KẾT CẤU]", "经济体制改革推动产业结构向高附加值方向转型升级。 (Cải cách thể chế kinh tế đã thúc đẩy cơ cấu ngành chuyển dịch sang hướng có giá trị gia tăng cao.)"),
    ("机制", "jīzhì", "Cơ chế vận hành [Hán Việt: CƠ CHẾ]", "建立科学高效的激励机制能充分激发员工的创新热情。 (Thiết lập một cơ chế khuyến khích khoa học và hiệu quả sẽ khơi dậy mạnh mẽ nhiệt huyết đổi mới của nhân viên.)"),
    ("模式", "móshì", "Mô hình kinh doanh [Hán Việt: MÔ THỨC]", "共享经济作为一种新兴商业模式彻底颠覆了传统业态。 (Kinh tế chia sẻ với tư cách là một mô hình kinh doanh mới nổi đã làm đảo lộn hoàn toàn các phương thức truyền thống.)"),
    ("平衡", "pínghéng", "Cân bằng cuộc sống và công việc [Hán Việt: BÌNH HÀNH]", "如何在快节奏的高强度工作中保持身心健康与生活平衡？ (Làm thế nào để duy trì sức khỏe thể chất tinh thần và sự cân bằng cuộc sống trong guồng quay công việc áp lực cao?)"),
    ("效益", "xiàoyì", "Hiệu ích / lợi ích kinh tế xã hội [Hán Việt: HIỆU ÍCH]", "项目实施后创造了显著的社会效益和可观的经济回报。 (Sau khi triển khai dự án đã tạo ra hiệu ích xã hội rõ rệt và lợi nhuận kinh tế đáng kể.)"),
    ("综合", "zōnghé", "Tổng hợp / toàn diện [Hán Việt: TỔNG HỢP]", "评估一个城市的发展不仅看GDP，更要看综合宜居指标。 (Đánh giá sự phát triển của một thành phố không chỉ nhìn vào GDP, mà còn phải nhìn vào các chỉ số đáng sống tổng hợp.)"),
    ("阶段", "jiēduàn", "Giai đoạn then chốt [Hán Việt: GIAI ĐOẠN]", "新产品目前已顺利进入临床试验的关键阶段。 (Sản phẩm mới hiện nay đã bước vào giai đoạn then chốt của thử nghiệm lâm sàng một cách thuận lợi.)"),
    ("指标", "zhǐbiāo", "Chỉ tiêu / chỉ số đo lường [Hán Việt: CHỈ TIÊU]", "各项宏观经济指标均表明当前国民经济运行稳中向好。 (Các chỉ tiêu kinh tế vĩ mô đều cho thấy hoạt động kinh tế quốc dân hiện tại đang phục hồi ổn định và khởi sắc.)"),
    ("监督", "jiāndū", "Giám sát / đôn đốc [Hán Việt: GIAM ĐỐC]", "强化食品药品监管部门的监督职能是保障民生的重中之重。 (Tăng cường chức năng giám sát của cơ quan quản lý thực phẩm và dược phẩm là trọng tâm hàng đầu để bảo đảm an sinh.)"),
    ("风险", "fēngxiǎn", "Rủi ro đầu tư [Hán Việt: PHONG HIỂM]", "高收益投资项目往往伴随着同样高昂的市场风险。 (Các dự án đầu tư có lợi nhuận cao thường đi kèm với những rủi ro thị trường lớn tương ứng.)"),
    ("矛盾", "máodùn", "Mâu thuẫn / xung đột lợi ích [Hán Việt: MÂU THUẪN]", "化解经济发展与环境保护之间的矛盾需要制度智慧。 (Giải quyết mâu thuẫn giữa phát triển kinh tế và bảo vệ môi trường đòi hỏi sự sáng suốt về mặt thể chế.)"),
    ("观念", "guānniàn", "Quan niệm / tư duy nhận thức [Hán Việt: QUAN NIỆM]", "随着时代的演进，人们对于职业平等的观念日益深入人心。 (Cùng với sự phát triển của thời đại, quan niệm về bình đẳng nghề nghiệp ngày càng thấm sâu vào lòng người.)"),
    ("本质", "běnzhì", "Bản chất sự vật [Hán Việt: BẢN CHẤT]", "透过错综复杂的表象，我们必须抓住事物内在的发展本质。 (Xuyên qua những hiện tượng bề ngoài phức tạp, chúng ta phải nắm bắt được bản chất phát triển bên trong của sự vật.)"),
    ("特征", "tèzhēng", "Đặc trưng nhận diện [Hán Việt: ĐẶC TRƯNG]", "数字化转型是第四次工业革命最核心的时代特征。 (Chuyển đổi số là đặc trưng thời đại cốt lõi nhất của cuộc Cách mạng công nghiệp lần thứ tư.)"),
    ("规律", "guīlǜ", "Quy luật tự nhiên [Hán Việt: QUY LUẬT]", "违背客观经济规律盲目扩张必将付出沉重的代价。 (Làm trái quy luật kinh tế khách quan để bành trướng mù quáng chắc chắn sẽ phải trả giá đắt.)"),
    ("逻辑", "luóji", "Tư duy logic [Hán Việt: LA TẬP]", "辩论选手的陈述条理清晰且严谨，具有极强的内在逻辑。 (Lời trình bày của thí sinh tranh biện rất mạch lạc và chặt chẽ, mang tính logic nội hàm vô cùng sắc bén.)"),
    ("现象", "xiànxiàng", "Hiện tượng xã hội [Hán Việt: HIỆN TƯỢNG]", "年轻人热衷于极简生活正在演变为一种普遍的文化现象。 (Giới trẻ say mê lối sống tối giản đang dần biến thành một hiện tượng văn hóa phổ biến.)"),
    ("原则", "yuánzé", "Nguyên tắc xử sự [Hán Việt: NGUYÊN TẮC]", "在商务谈判中，我们始终坚持平等互利、合作共赢的基本原则。 (Trong đàm phán thương mại, chúng tôi luôn kiên trì nguyên tắc bình đẳng cùng có lợi và hợp tác đôi bên cùng thắng.)"),
    ("因素", "yīnsù", "Yếu tố ảnh hưởng [Hán Việt: NHÂN TỐ]", "利率变动是影响居民购房意愿的最直接也是最敏感的因素。 (Biến động lãi suất là yếu tố trực tiếp và nhạy cảm nhất ảnh hưởng đến ý định mua nhà của người dân.)"),
    ("体系", "tǐxì", "Hệ thống / chỉnh thể [Hán Việt: THỂ HỆ]", "构建现代化的职业教育培训体系能够有力支撑制造业升级。 (Xây dựng hệ thống đào tạo giáo dục nghề nghiệp hiện đại hóa có thể hỗ trợ đắc lực cho việc nâng cấp ngành sản xuất chế tạo.)"),
    ("途径", "tújìng", "Con đường / lộ trình giải pháp [Hán Việt: ĐỒ KÍNH]", "自主研发与技术引进是实现工业现代化并行的两条有效途径。 (Tự chủ nghiên cứu phát triển và tiếp thu công nghệ là hai lộ trình song hành hiệu quả để hiện đại hóa công nghiệp.)"),
    ("前景", "qiánjǐng", "Triển vọng tương lai [Hán Việt: TIỀN CẢNH]", "清洁能源汽车在海内外市场展现出无限广阔的商业前景。 (Ô tô năng lượng sạch đang mở ra triển vọng thương mại vô cùng rộng lớn ở cả thị trường trong nước lẫn quốc tế.)"),
    ("程度", "chéngdù", "Mức độ / trình độ [Hán Việt: TRÌNH ĐỘ]", "自动化流水线的使用在很大程度上减轻了工人的体力劳动负担。 (Việc sử dụng dây chuyền tự động hóa đã giảm nhẹ gánh nặng lao động chân tay cho công nhân ở mức độ rất lớn.)"),
    ("背景", "bèijǐng", "Bối cảnh thời đại [Hán Việt: BỐI CẢNH]", "在全球化背景下，任何国家都无法在孤立中实现长久繁荣。 (Dưới bối cảnh toàn cầu hóa, không một quốc gia nào có thể đạt được sự thịnh vượng lâu dài trong cô lập.)"),
    ("状况", "zhuàngkuàng", "Tình trạng / hiện trạng [Hán Việt: TRẠNG HUỐNG]", "最新的年度体检报告详细记录了每位员工的生理健康状况。 (Báo cáo khám sức khỏe định kỳ hàng năm mới nhất ghi chép chi tiết tình trạng sức khỏe thể chất của mỗi nhân viên.)"),
    ("范围", "fànwéi", "Phạm vi áp dụng [Hán Việt: PHẠM VI]", "这项新劳动保障政策的覆盖范围将逐步拓展至全国灵活就业人员。 (Phạm vi bao phủ của chính sách bảo trợ lao động mới này sẽ từng bước mở rộng tới lao động tự do toàn quốc.)"),
    ("基础设施", "jīchǔ shèshī", "Cơ sở hạ tầng thiết yếu [Hán Việt: CƠ SỞ THIẾT THI]", "加大对偏远农村地区数字化基础设施的投入有助于缩小数字鸿沟。 (Gia tăng đầu tư vào cơ sở hạ tầng số hóa ở các vùng nông thôn hẻo lánh giúp thu hẹp khoảng cách công nghệ.)"),
    ("可持续", "kěchíxù", "Bền vững lâu dài [Hán Việt: KHẢ TRÌ TỤC]", "推行循环经济模式是实现经济社会高质量可持续发展的必由之路。 (Thúc đẩy mô hình kinh tế tuần hoàn là con đường tất yếu để đạt được sự phát triển bền vững chất lượng cao.)"),
    ("自主创新", "zìzhǔ chuàngxīn", "Tự chủ đổi mới sáng tạo [Hán Việt: TỰ CHỦ SÁNG TÂN]", "唯有坚持自主创新，才能在国际前沿科学竞争中牢牢把握战略主动权。 (Chỉ có kiên trì tự chủ đổi mới sáng tạo mới có thể nắm chắc thế chủ động chiến lược trong cạnh tranh khoa học mũi nhọn quốc tế.)"),
    ("综合国力", "zōnghé guólì", "Sức mạnh tổng hợp quốc gia [Hán Việt: TỔNG HỢP QUỐC LỰC]", "科技实力的稳步提升直接推动了国家综合国力迈上崭新的台阶。 (Thực lực khoa học công nghệ được nâng cao ổn định đã trực tiếp thúc đẩy sức mạnh tổng hợp quốc gia bước lên một nấc thang mới.)")
]

deck_hsk5 = {
    "name": "Từ Vựng HSK 5 Chinh Phục Điểm Cao - Xã Hội & Kinh Tế",
    "description": "50 từ vựng và cụm từ HSK 5 cao cấp hay xuất hiện nhất trong phần Đọc hiểu (Yuedu) và Viết luận (Xiezuo), chìa khóa chinh phục mức điểm 250+ kỳ thi HSK 5.",
    "source_language": "zh",
    "target_language": "vi",
    "category": "hsk_5",
    "tags": ["hsk", "hsk5", "chinese", "advanced", "society"],
    "image_path": COVER_HSK5_DST if os.path.exists(COVER_HSK5_DST) else None,
    "front_fields": ["word", "phonetic"],
    "back_fields": ["meaning", "example"],
    "cards": []
}

for front, phonetic, back, ex in hsk5_cards_raw:
    deck_hsk5["cards"].append({
        "front": front,
        "front_phonetic": phonetic,
        "back": back,
        "examples": [ex],
        "tags": ["hsk", "hsk5"]
    })

def main():
    reg = load_registry()
    print("[*] Kiểm tra trùng lặp từ vựng tiếng Trung...")
    hsk3_words = [c["front"] for c in deck_hsk3["cards"]]
    hsk5_words = [c["front"] for c in deck_hsk5["cards"]]
    
    dup_hsk3, new_hsk3 = check_words("zh", hsk3_words, reg)
    dup_hsk5, new_hsk5 = check_words("zh", hsk5_words, reg)
    
    print(f"  - HSK 3: {len(new_hsk3)}/{len(hsk3_words)} từ mới (Trùng: {len(dup_hsk3)})")
    if dup_hsk3:
        print(f"    Trùng: {list(dup_hsk3.keys())}")
        
    print(f"  - HSK 5: {len(new_hsk5)}/{len(hsk5_words)} từ mới (Trùng: {len(dup_hsk5)})")
    if dup_hsk5:
        print(f"    Trùng: {list(dup_hsk5.keys())}")

    out_hsk3 = os.path.join(TMP_DIR, "hsk3_standard_core.json")
    out_hsk5 = os.path.join(TMP_DIR, "hsk5_high_score.json")

    with open(out_hsk3, "w", encoding="utf-8") as f:
        json.dump({"decks": [deck_hsk3]}, f, ensure_ascii=False, indent=2)
    print(f"[+] Đã lưu HSK 3 deck: {out_hsk3}")

    with open(out_hsk5, "w", encoding="utf-8") as f:
        json.dump({"decks": [deck_hsk5]}, f, ensure_ascii=False, indent=2)
    print(f"[+] Đã lưu HSK 5 deck: {out_hsk5}")

if __name__ == "__main__":
    main()
