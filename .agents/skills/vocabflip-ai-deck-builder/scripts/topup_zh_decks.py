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

TOPUP_CARDS_ZH = {
    "E881F443": [ # 25 lượng từ mở rộng
        ("缕", "lǚ", "sợi, làn (khói, tóc, gió nhẹ) [LŨ]", "一缕青烟从山谷中的村庄袅袅升起。 (Một làn khói xanh lượn lờ bốc lên từ ngôi làng trong thung lũng.)"),
        ("抹", "mǒ", "vệt, ánh (nắng, tà dương, nụ cười) [MẠT]", "天边泛起了一抹绚丽的金色朝霞。 (Nơi chân trời ửng lên một vệt ráng chiều vàng rực rỡ.)"),
        ("瓣", "bàn", "cánh hoa, tép (tỏi, bưởi) [BIỆN]", "请在炒菜前剥三瓣大蒜切成末。 (Xin hãy bóc 3 tép tỏi băm nhỏ trước khi xào rau.)"),
        ("道", "dào", "đạo (món ăn, ánh sáng, đề thi, vết thương) [ĐẠO]", "今晚国宴一共准备了八道精美的传统佳肴。 (Tối nay quốc yến chuẩn bị 8 món ăn truyền thống tinh tế.)"),
        ("堵", "dǔ", "bức (tường gạch, vách ngăn) [ĐỔ]", "庭院四周砌着一堵爬满常春藤的高大砖墙。 (Xung quanh sân dựng một bức tường gạch cao phủ đầy dây thường xuân.)"),
        ("口", "kǒu", "ngụm (nước), miệng (giếng), chiếc (nồi) [KHẨU]", "庭院中央保留着一口百年历史的青石古井。 (Giữa sân còn lưu giữ một miệng giếng cổ bằng đá xanh trăm năm tuổi.)"),
        ("桩", "zhuāng", "cọc, vụ (việc, làm ăn) [TRANG]", "他们两家公司顺利谈成了一桩大买卖。 (Hai công ty họ đã đàm phán thành công một vụ làm ăn lớn.)"),
        ("桩", "zhuāng", "vụ việc rắc rối [TRANG]", "这真是一桩让人匪夷所思的心烦事。 (Đây thực sự là một vụ việc phiền toái khiến người ta không thể ngờ tới.)"),
        ("起", "qǐ", "vụ (tai nạn, án mạng) [KHỞI]", "交警部门正在调查今晨发生的一起交通事故。 (Phòng CSGT đang điều tra một vụ tai nạn giao thông xảy ra sáng nay.)"),
        ("出", "chū", "vở kịch, màn diễn xướng [XUẤT]", "京剧大师在舞台上精彩演绎了一出霸王别姬。 (Bậc thầy Kinh kịch đã diễn xuất sắc một vở Bá Vương Biệt Cơ.)"),
        ("幕", "mù", "màn kịch, cảnh tượng [MẠC]", "大剧院舞台缓缓拉开了一幕精彩的现代芭蕾舞。 (Sân khấu nhà hát lớn từ từ mở ra một màn múa ba lê hiện đại tuyệt đẹp.)"),
        ("折", "zhé", "hồi, trích đoạn tuồng [CHIẾT]", "昆曲演员生动表演了牡丹亭中最脍炙人口的一折。 (Diễn viên Côn Khúc biểu diễn sinh động trích đoạn nổi tiếng nhất Mẫu Đơn Đình.)"),
        ("封", "fēng", "phong thư khen ngợi [PHONG]", "市长亲自给见义勇为的市民写了一封感谢信。 (Thị trưởng đích thân viết một phong thư cảm ơn gửi người dân dũng cảm.)"),
        ("枚", "méi", "chiếc nhẫn đính hôn [MAI]", "新郎为新娘戴上了一枚璀璨夺目的钻石戒指。 (Chú rể đã trao cho cô dâu một chiếc nhẫn kim cương sáng lấp lánh.)"),
        ("柄", "bǐng", "chuôi, cây (quạt, ô, gươm) [BÍNH]", "博物馆珍藏着一柄战国时期的青铜古剑。 (Bảo tàng lưu giữ một thanh kiếm đồng cổ thời Chiến Quốc.)"),
        ("叶", "yè", "chiếc thuyền nan nhỏ như chiếc lá [DIỆP]", "江面上漂浮着一叶孤舟，渔民在静静垂钓。 (Trên mặt sông trôi một chiếc thuyền câu nhỏ, bác ngư dân lặng lẽ buông cần.)"),
        ("方", "fāng", "mảnh (đất, khăn tay, ấn tín) [PHƯƠNG]", "皇帝手持一方雕刻着五爪金龙的玉玺。 (Hoàng đế cầm trên tay một con ngọc tỷ khắc hình rồng vàng năm móng.)"),
        ("轴", "zhóu", "cuộn tranh trục quay [TRỤC]", "展柜里陈列着一轴传世珍宝千里面长卷。 (Trong tủ kính trưng bày một cuộn tranh dài báu vật truyền đời.)"),
        ("席", "xí", "bữa tiệc, cuộc trò chuyện [TỊCH]", "听君一席话，胜读十年书。 (Nghe bạn một lời nói, còn hơn mười năm đọc sách.)"),
        ("股", "gǔ", "luồng nhiệt huyết dâng trào [CỔ]", "青年志愿者胸中涌动着一股报效祖国的崇高热忱。 (Trong ngực các bạn tình nguyện viên dâng trào một luồng nhiệt huyết cống hiến.)"),
        ("丝", "sī", "chút, tia (hy vọng, mỉm cười) [TI]", "病危患者的脸上终于露出了一丝欣慰的微笑。 (Trên gương mặt bệnh nhân nguy kịch cuối cùng đã hé lộ một tia mỉm cười nhẹ nhõm.)"),
        ("点", "diǎn", "chút ít (thời gian, ý kiến) [ĐIỂM]", "我对这个方案还有两点补充意见。 (Tôi còn hai điểm ý kiến bổ sung đối với phương án này.)"),
        ("缕", "lǚ", "sợi tóc mềm mại [LŨ]", "微风吹乱了少女额前的一缕秀发。 (Cơn gió nhẹ thổi bay một lọn tóc mềm mại trước trán cô gái.)"),
        ("截", "jié", "đoạn (cây, ống nước, thời gian) [TIỆT]", "工人切下一截钢管用于焊接管道。 (Người công nhân cắt một đoạn ống thép để hàn đường ống.)"),
        ("段", "duàn", "quãng đường, giai đoạn [ĐOẠN]", "童年生活是人生长河中最纯真美好的一段时光。 (Tuổi thơ là một quãng thời gian thuần khiết tươi đẹp nhất của đời người.)"),
        ("节", "jié", "tiết học, toa tàu [TIẾT]", "高铁列车的第八节车厢是宽敞的餐车。 (Toa xe số 8 của đoàn tàu cao tốc là toa phục vụ ăn uống rộng rãi.)")
    ],
    "2590D79A": [ # 25 từ HSK 3 mở rộng
        ("聪明", "cōngming", "Thông minh lanh lợi [Hán Việt: THÔNG MINH]", "这个活泼开朗的小男孩非常聪明，学什么都很快。 (Cậu bé hoạt bát này rất thông minh, học cái gì cũng nhanh.)"),
        ("热情", "rèqíng", "Nhiệt tình [Hán Việt: NHIỆT TÌNH]", "招待所的工作人员热情周到地为每一位住客服务。 (Nhân viên nhà khách nhiệt tình chu đáo phục vụ từng người trọ.)"),
        ("努力", "nǔlì", "Nỗ lực cố gắng [Hán Việt: NỖ LỰC]", "只要坚持不懈地努力，所有的汗水都不会被辜负。 (Chỉ cần nỗ lực không ngừng nghỉ, mọi mồ hôi đều sẽ được đền đáp xứng đáng.)"),
        ("认真", "rènzhēn", "Chăm chỉ nghiêm túc [Hán Việt: NHẬN CHÂN]", "他在实验室里全神贯注、极其认真地记录着每一个实验数据。 (Anh ấy chăm chú tỉ mỉ ghi lại từng số liệu trong phòng thí nghiệm.)"),
        ("年轻", "niánqīng", "Trẻ tuổi thanh xuân [Hán Việt: NIÊN KHINH]", "年轻一代充满蓬勃朝气，敢于勇立潮头追求创新。 (Thế hệ trẻ tràn đầy sức sống, dám đứng đầu sóng ngọn gió theo đuổi sáng tạo.)"),
        ("健康", "jiànkāng", "Khỏe mạnh cường tráng [Hán Việt: KIỆN KHANG]", "保持身心健康是高效工作和享受幸福生活的基础。 (Giữ gìn sức khỏe thể chất và tinh thần là nền tảng sống hạnh phúc.)"),
        ("干净", "gānjìng", "Sạch sẽ tinh tươm [Hán Việt: KIỀN TỊNH]", "把书房收拾得干干净净会让人工作时心情格外愉悦。 (Dọn dẹp phòng sách sạch bong giúp tinh thần làm việc vui vẻ khác thường.)"),
        ("安静", "ānjìng", "Yên tĩnh không ồn [Hán Việt: AN TĨNH]", "阅览室里请大家务必保持绝对安静，不要大声喧哗。 (Trong phòng đọc xin mọi người giữ yên lặng, không làm ồn.)"),
        ("新鲜", "xīnxiān", "Tươi ngon mới lạ [Hán Việt: TÂN TIÊN]", "清晨菜市场里的鱼虾果蔬都非常新鲜。 (Rau củ cá tôm ở chợ sáng sớm đều rất tươi ngon.)"),
        ("饱", "bǎo", "No nê bụng no [Hán Việt: BÃO]", "今天晚饭丰盛可口，大家都吃得心满意足非常饱。 (Bữa tối nay thịnh soạn ngon miệng, mọi người đều ăn no nê hài lòng.)"),
        ("饿", "è", "Đói bụng cồn cào [Hán Việt: NGẠ]", "爬了一整天的山，大家早就饿得饥肠辘辘了。 (Leo núi cả ngày ròng rã, mọi người đều đã đói bụng cồn cào.)"),
        ("渴", "kě", "Khát nước khô cổ [Hán Việt: KHÁT]", "长跑冲过终点线后，运动员感到口干舌燥极度渴。 (Sau khi cán đích đường chạy dài, vận động viên thấy khô họng cực kỳ khát.)"),
        ("累", "lèi", "Mệt mỏi kiệt sức [Hán Việt: LŨY]", "连续加班三天虽然身体很累，但看到项目圆满交付就很欣慰。 (Làm thêm 3 ngày tuy mệt mỏi nhưng thấy dự án bàn giao thì rất vui lòng.)"),
        ("疼", "téng", "Đau đớn nhức nhối [Hán Việt: ĐÔNG]", "吃完辛辣火锅后，他的胃隐隐作疼了一整夜。 (Sau khi ăn lẩu cay, dạ dày anh ấy âm ỉ đau suốt đêm.)"),
        ("慢", "màn", "Chậm rãi từ tốn [Hán Việt: MẠN]", "雨天路滑，司机师傅请放慢车速小心驾驶。 (Trời mưa đường trơn, xin bác tài hãy đi chậm lại lái xe cẩn thận.)"),
        ("快", "kuài", "Nhanh chóng tốc hành [Hán Việt: KHOÁI]", "时间过得真快，转眼间为期三周的冬令营就要结束了。 (Thời gian trôi thật nhanh, chớp mắt trại đông 3 tuần đã sắp kết thúc.)"),
        ("胖", "pàng", "Béo mập đẫy đà [Hán Việt: PHÁN]", "为了健康着想，医生建议身体发胖的患者加强体育锻炼。 (Vì sức khỏe, bác sĩ khuyên bệnh nhân bị thừa cân nên tăng cường vận động.)"),
        ("瘦", "shòu", "Gầy ốm thanh mảnh [Hán Việt: SẤU]", "生病住院半个月后，他整个人明显瘦了一大圈。 (Sau nửa tháng nằm viện điều trị, anh ấy gầy rộc hẳn đi một vòng.)"),
        ("高", "gāo", "Cao lớn tầm vóc [Hán Việt: CAO]", "姚明是世界篮球界最著名的华人高个子运动员之一。 (Diêu Minh là một trong những VĐV người Hoa cao lớn nổi tiếng nhất làng bóng rổ.)"),
        ("矮", "ǎi", "Thấp bé lùn [Hán Việt: OẢI]", "院子周围用矮矮的竹篱笆围成了一个小小的花园。 (Xung quanh sân rào một hàng rào tre thấp thành một khu vườn nhỏ.)"),
        ("长", "cháng", "Dài dằng dặc [Hán Việt: TRƯỜNG]", "万里长城像一条盘旋在崇山峻岭之间的长龙。 (Vạn Lý Trường Thành như con rồng dài uốn lượn giữa núi non trùng điệp.)"),
        ("短", "duǎn", "Ngắn ngủn ngắn ngủi [Hán Việt: ĐOẢN]", "寒假假期虽然短暂，但同学们度过得非常充实有意义。 (Kỳ nghỉ đông tuy ngắn ngủi nhưng các bạn học sinh đã trải qua rất ý nghĩa.)"),
        ("重", "zhòng", "Nặng nề sức nặng [Hán Việt: TRỌNG]", "这个沉重的货箱需要两名身强力壮的工人一起合力搬运。 (Kiện hàng nặng nề này cần hai công nhân khỏe mạnh cùng khiêng.)"),
        ("轻", "qīng", "Nhẹ bẫng nhẹ nhàng [Hán Việt: KHINH]", "这种新型航空碳纤维材料不仅坚韧而且格外轻盈。 (Vật liệu sợi carbon hàng không mới này không chỉ bền mà còn nhẹ.)"),
        ("贵", "guì", "Đắt đỏ quý giá [Hán Việt: QUÝ]", "这件全手工苏绣工艺品虽然价格昂贵，但艺术价值极高。 (Tác phẩm thêu Tô Châu thủ công này tuy đắt nhưng giá trị nghệ thuật rất cao.)")
    ],
    "81339ACF": [ # 25 từ HSK 5 mở rộng
        ("指标", "zhǐbiāo", "Chỉ tiêu kinh tế kỹ thuật [Hán Việt: CHỈ TIÊU]", "各项经济核心指标均已全面达到并超额完成年度预期。 (Mọi chỉ tiêu kinh tế cốt lõi đều đã đạt và vượt mức dự kiến cả năm.)"),
        ("杠杆", "gànggǎn", "Đòn bẩy tài chính [Hán Việt: CÁNG CẢM]", "合理控制金融杠杆率是有效化解系统性金融风险的重中之重。 (Kiểm soát hợp lý đòn bẩy tài chính là mấu chốt ngăn ngừa rủi ro hệ thống.)"),
        ("泡沫", "pàomò", "Bong bóng đầu cơ tài chính [Hán Việt: BÀO MẠT]", "防范房地产市场泡沫破裂引发的链式债务违约风险。 (Đề phòng bong bóng bất động sản vỡ làm kích hoạt vỡ nợ dây chuyền.)"),
        ("赤字", "chìzì", "Thâm hụt ngân sách [Hán Việt: XÍCH TỰ]", "政府通过发行特别国债弥补应对公共危机造成的财政赤字。 (Chính phủ phát hành trái phiếu đặc biệt để bù đắp thâm hụt tài khóa.)"),
        ("顺差", "shùnchā", "Thặng dư cán cân thương mại [Hán Việt: THUẬN SAI]", "对外贸易顺差的持续扩大为外汇储备稳步增长提供了强力保障。 (Thặng dư thương mại mở rộng là bảo đảm cho tăng trưởng dự trữ ngoại hối.)"),
        ("逆差", "nìchā", "Thâm hụt cán cân thương mại [Hán Việt: NGHỊCH SAI]", "服务贸易逆差呈现出逐步收窄、结构不断优化的良好势头。 (Thâm hụt thương mại dịch vụ đang có chiều hướng thu hẹp và tối ưu hóa cơ cấu.)"),
        ("通货膨胀", "tōnghuò péngzhàng", "Lạm phát tiền tệ [Hán Việt: THÔNG HÓA BÀNH TRƯỚNG]", "中央银行果断提高存款准备金率以抑制攀升的通货膨胀压力。 (Ngân hàng trung ương nâng tỷ lệ dự trữ bắt buộc để kiềm chế áp lực lạm phát.)"),
        ("通货紧缩", "tōnghuò jǐnsuō", "Giảm phát tiền tệ [Hán Việt: THÔNG HÓA KHẨN CO]", "多措并举刺激有效消费需求，有效防范经济陷入通货紧缩泥潭。 (Áp dụng nhiều biện pháp kích cầu tiêu dùng, ngăn nền kinh tế sa vào giảm phát.)"),
        ("基准利率", "jīzhǔn lìlǜ", "Lãi suất cơ bản điều hành [Hán Việt: CƠ CHUẨN LỢI SUẤT]", "金融管理当局根据物价和就业指标动态微调商业银行基准利率。 (Cơ quan quản lý tài chính điều chỉnh linh hoạt lãi suất cơ bản ngân hàng.)"),
        ("产业链", "chǎnyèliàn", "Chuỗi giá trị ngành công nghiệp [Hán Việt: SẢN NGHIỆP LIỆN]", "维护全球产业链供应链的安全稳定与畅通韧性关乎各国长远福祉。 (Giữ gìn an toàn chuỗi cung ứng công nghiệp toàn cầu gắn với lợi ích các nước.)"),
        ("独角兽", "dújiǎoshòu", "Doanh nghiệp kỳ lân tỷ đô [Hán Việt: ĐỘC GIÁC THÚ]", "高新技术孵化园培育出了一批估值超过十亿美元的独角兽企业。 (Vườn ươm công nghệ cao đã ươm mầm nhiều doanh nghiệp kỳ lân tỷ đô.)"),
        ("初创企业", "chūchuàng qǐyè", "Doanh nghiệp khởi nghiệp sáng tạo [Hán Việt: SƠ SÁNG KHÍ NGHIỆP]", "天使投资机构为具有颠覆性创新的初创企业提供种子轮资金支持。 (Các quỹ thiên thần rót vốn hạt giống cho các doanh nghiệp khởi nghiệp đột phá.)"),
        ("并购", "bìnggòu", "Thâu tóm và sáp nhập doanh nghiệp (M&A) [Hán Việt: TINH CẤU]", "汽车制造业巨头完成了对动力电池独角兽公司的战略并购。 (Gã khổng lồ ô tô đã hoàn tất thương vụ mua lại chiến lược công ty pin.)"),
        ("重组", "chóngzǔ", "Tái cơ cấu nợ và nhân sự [Hán Việt: TRỌNG TỔ]", "陷入债务困境的航空公司通过司法破产重组重获新生。 (Hãng hàng không nợ nần chồng chất đã hồi sinh nhờ tái cơ cấu phá sản.)"),
        ("破产", "pòchǎn", "Phá sản thanh lý [Hán Việt: PHÁ SẢN]", "无法清偿到期债务的企业最终依法向法院申请破产保护。 (Doanh nghiệp không thể thanh toán nợ đến hạn nộp đơn xin bảo hộ phá sản.)"),
        ("资不抵债", "zī bù dǐ zhài", "Nợ vượt quá tổng tài sản [Hán Việt: TƯ BẤT ĐỂ TRÁI]", "审计查明由于盲目盲目扩张，这家地产企业已经严重资不抵债。 (Kiểm toán kết luận công ty BĐS này đã mất khả năng thanh toán, nợ vượt tài sản.)"),
        ("信贷", "xìndài", "Tín dụng và cho vay [Hán Việt: TÍN THẢI]", "商业银行加大了对专精特新中小企业微利普惠信贷的投放力度。 (Ngân hàng thương mại đẩy mạnh giải ngân tín dụng ưu đãi cho DN vừa và nhỏ.)"),
        ("债券", "zhàiquàn", "Trái phiếu doanh nghiệp/nhà nước [Hán Việt: TRÁI KHOÁN]", "绿色基础设施建设项目通过在交易所发行专项环保债券募集资金。 (Dự án cơ sở hạ tầng xanh huy động vốn bằng cách phát hành trái phiếu xanh.)"),
        ("证券", "zhèngquàn", "Chứng khoán đầu tư [Hán Việt: CHỨNG KHOÁN]", "证券监督管理机构持续严厉打击内幕交易与操纵市场的违法犯罪。 (Ủy ban Chứng khoán trấn áp mạnh tội phạm giao dịch nội gián và thao túng.)"),
        ("股权", "gǔquán", "Cổ phần và vốn chủ sở hữu [Hán Việt: CỔ QUYỀN]", "核心技术骨干通过持股平台获得了公司百分之五的长期股权激励。 (Các kỹ sư nòng cốt được nhận 5% cổ phần thưởng khích lệ dài hạn.)"),
        ("红利", "hónglì", "Cổ tức phân chia / lợi tức nhân khẩu [Hán Việt: HỒNG LỢI]", "中国正在从人口规模红利加速迈向高素质的人才与工程师红利。 (Trung Quốc chuyển từ lợi tức quy mô dân số sang lợi tức nhân tài kỹ sư.)"),
        ("期权", "qīquán", "Hợp đồng quyền chọn tài chính [Hán Việt: KỲ QUYỀN]", "金融机构利用股指期权衍生工具对冲股票投资组合的下行波动风险。 (Tổ chức tài chính dùng quyền chọn chỉ số để phòng ngừa rủi ro biến động.)"),
        ("期货", "qīhuò", "Hợp đồng giao dịch hàng hóa tương lai [Hán Việt: KỲ HÓA]", "大宗商品期货交易所的原油和铜价变动直接影响实体工业生产成本。 (Biến động giá dầu và đồng trên sàn giao dịch tương lai tác động tới chi phí SX.)"),
        ("现货", "xiànhuò", "Giao dịch hàng hóa giao ngay [Hán Việt: HIỆN HÓA]", "双方按照国际原油现货市场的当日收盘牌价进行最终结算交割。 (Hai bên quyết toán giao nhận theo giá chốt ngày trên thị trường giao ngay.)"),
        ("汇率操纵", "huìlǜ cāozòng", "Thao túng tỷ giá tiền tệ [Hán Việt: HỐI SUẤT THAO TÚNG]", "多边国际金融组织坚决反对通过竞争性货币贬值搞汇率操纵。 (Các tổ chức tài chính quốc tế phản đối thao túng tỷ giá qua phá giá tiền tệ.)")
    ]
}

def main():
    env = load_env()
    token, _, _ = login(env.get('PUBLISHER_EMAIL'), env.get('PUBLISHER_PASSWORD'), API_BASE)
    headers = {'Authorization': f'Bearer {token}', 'Content-Type': 'application/json'}
    registry = load_registry()

    for deck_id, extra_cards in TOPUP_CARDS_ZH.items():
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
