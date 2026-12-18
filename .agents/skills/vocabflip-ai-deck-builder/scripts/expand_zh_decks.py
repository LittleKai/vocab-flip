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

ZH_BUSINESS_NEW = [
    ("签约", "qiānyuē", "Ký kết hợp đồng [Hán Việt: THIÊM ƯỚC]", "双方代表今天下午正式举行签约仪式。 (Đại diện hai bên chiều nay chính thức tổ chức lễ ký kết hợp đồng.)"),
    ("违约金", "wéiyuējīn", "Tiền phạt vi phạm hợp đồng [Hán Việt: VI ƯỚC KIM]", "若未按期交货，需支付合同总额百分之五的违约金。 (Nếu không giao hàng đúng hạn, phải nộp phạt 5% tổng giá trị hợp đồng.)"),
    ("定金", "dìngjīn", "Tiền đặt cọc [Hán Việt: ĐỊNH KIM]", "签订意向书后，买方需在三日内支付三成定金。 (Sau khi ký thư bày tỏ ý định, bên mua phải nộp 30% tiền đặt cọc trong 3 ngày.)"),
    ("货款", "huòkuǎn", "Tiền hàng / thanh toán tiền hàng [Hán Việt: HÓA KHOẢN]", "我方已收到全部货款，明天安排发货。 (Bên chúng tôi đã nhận đủ tiền hàng, ngày mai sẽ thu xếp giao hàng.)"),
    ("汇率", "huìlǜ", "Tỷ giá hối đoái ngoại tệ [Hán Việt: HỐI SUẤT]", "国际外汇市场上人民币汇率保持稳定。 (Tỷ giá đồng Nhân dân tệ trên thị trường ngoại hối quốc tế duy trì ổn định.)"),
    ("报销", "bàoxiāo", "Thanh toán lại công tác phí [Hán Việt: BÁO TIÊU]", "请把出差的所有机票和酒店发票拿去财务部报销。 (Xin hãy cầm hóa đơn vé máy bay và khách sạn công tác lên phòng tài chính thanh toán.)"),
    ("年终奖", "niánzhōngjiǎng", "Tiền thưởng cuối năm (tháng 13) [Hán Việt: NIÊN CHUNG TƯỞNG]", "公司今年业绩优异，员工都拿到了丰厚的年终奖。 (Năm nay công ty đạt thành tích xuất sắc, nhân viên đều nhận thưởng Tết hậu hĩnh.)"),
    ("涨薪", "zhǎngxīn", "Tăng lương / nâng bậc lương [Hán Việt: CHƯỞNG TÂN]", "经过年度考核，优秀员工获得了百分之十的涨薪。 (Sau kỳ đánh giá năm, những nhân viên xuất sắc được tăng 10% lương.)"),
    ("跳槽", "tiàocáo", "Nhảy việc / chuyển công ty khác [Hán Việt: KHIÊU TÀO]", "他在那家企业积累了丰富经验后跳槽到了跨国集团。 (Sau khi tích lũy nhiều kinh nghiệm ở doanh nghiệp đó, anh ấy đã nhảy việc sang tập đoàn đa quốc gia.)"),
    ("辞职", "cízhí", "Từ chức / xin thôi việc [Hán Việt: TỪ CHỨC]", "经理因个人职业规划向董事长递交了辞职信。 (Giám đốc đã nộp đơn xin thôi việc lên chủ tịch vì định hướng nghề nghiệp cá nhân.)"),
    ("招聘会", "zhāopìnhuì", "Ngày hội việc làm / tuyển dụng [Hán Việt: CHIÊU SÍNH HỘI]", "本周末大学体育馆将举办春季大型校园招聘会。 (Cuối tuần này tại nhà thi đấu đại học sẽ diễn ra ngày hội tuyển dụng mùa xuân quy mô lớn.)"),
    ("履历表", "lǚlìbiǎo", "Sơ yếu lý lịch / CV xin việc [Hán Việt: LÝ LỊCH BIỂU]", "请在履历表中详细列出您过去参与过的重大项目。 (Xin hãy liệt kê chi tiết các dự án lớn bạn từng tham gia trong bản lý lịch.)"),
    ("试用期", "shìyòngqī", "Thời gian thử việc [Hán Việt: THÍ DỤNG KỲ]", "新入职员工的试用期通常为三个月至半年。 (Thời gian thử việc của nhân viên mới thường từ ba tháng đến nửa năm.)"),
    ("转正", "zhuǎnzhèng", "Trở thành nhân viên chính thức [Hán Việt: CHUYỂN CHÍNH]", "考核合格后，人事部门将通知你办理转正手续。 (Sau khi đạt đánh giá, phòng nhân sự sẽ thông báo bạn làm thủ tục chuyển chính thức.)"),
    ("加班费", "jiābānfèi", "Tiền lương làm thêm giờ (OT) [Hán Việt: GIA BAN PHÍ]", "劳动法严格规定了节假日加班费的计算标准。 (Luật lao động quy định nghiêm ngặt tiêu chuẩn tính tiền làm thêm giờ ngày lễ tết.)"),
    ("出差补贴", "chūchāi bǔtiē", "Phụ cấp công tác xa [Hán Việt: XUẤT SAI BỔ THIẾP]", "员工前往一线城市出差每天可享受专项出差补贴。 (Nhân viên đi công tác các thành phố lớn mỗi ngày được hưởng phụ cấp công tác đặc biệt.)"),
    ("交税", "jiāoshuì", "Nộp thuế thu nhập / đóng thuế [Hán Việt: GIAO THUẾ]", "依法交税是每个企业和公民应尽的法定义务。 (Nộp thuế theo luật định là nghĩa vụ của mọi doanh nghiệp và công dân.)"),
    ("审计报告", "shěnjì bàogào", "Báo cáo kiểm toán [Hán Việt: THẨM KẾ BÁO CÁO]", "四大会计师事务所出具了无保留意见的审计报告。 (Công ty kiểm toán Big 4 đã đưa ra báo cáo kiểm toán với ý kiến chấp nhận toàn phần.)"),
    ("供应链", "gōngyìngliàn", "Chuỗi cung ứng sản xuất [Hán Việt: CUNG ỨNG LIỆN]", "数字化转型有助于提高整条供应链的协同效率。 (Chuyển đổi số giúp nâng cao hiệu quả phối hợp của toàn bộ chuỗi cung ứng.)"),
    ("质检", "zhìjiǎn", "Kiểm tra chất lượng sản phẩm (QC) [Hán Việt: CHẤT KIỂM]", "每一批出厂的电子产品都要经过严格的质检流程。 (Mỗi lô hàng điện tử xuất xưởng đều phải trải qua quy trình kiểm tra chất lượng nghiêm ngặt.)"),
    ("仓储", "cāngchǔ", "Kho bãi lưu trữ hàng hóa [Hán Việt: THƯƠNG TRỮ]", "大型电商平台在全国各大枢纽城市建立了智能仓储中心。 (Sàn thương mại điện tử lớn đã thiết lập các trung tâm kho bãi thông minh tại các thành phố đầu mối.)"),
    ("物流单号", "wùliú dānhào", "Mã vận đơn bưu kiện [Hán Việt: VẬT LƯU ĐƠN HÀO]", "买家可以通过物流单号实时追踪包裹运输动态。 (Người mua có thể tra cứu hành trình kiện hàng theo thời gian thực bằng mã vận đơn.)"),
    ("索赔", "suǒpéi", "Đòi bồi thường thiệt hại [Hán Việt: TÁC BỒI]", "货物在海上运输途中受损，进口商向保险公司提出了索赔。 (Hàng hóa bị hỏng trong quá trình vận chuyển đường biển, nhà nhập khẩu đã yêu cầu bảo hiểm bồi thường.)"),
    ("代理商", "dàilǐshāng", "Nhà phân phối / đại lý ủy quyền [Hán Việt: ĐẠI LÝ THƯƠNG]", "我们正在华南地区物色有实力的独家代理商。 (Chúng tôi đang tìm kiếm các đại lý độc quyền có năng lực tại khu vực Nam Trung Quốc.)"),
    ("营业额", "yíngyè'é", "Doanh thu hoạt động kinh doanh [Hán Việt: DOANH NGHIỆP NGẠCH]", "该连锁餐厅今年第三季度的营业额突破了五千万元。 (Doanh thu quý 3 năm nay của chuỗi nhà hàng đã vượt mốc 50 triệu tệ.)")
]

ZH_MEASURE_NEW = [
    ("顶", "dǐng", "lượng từ cho mũ, nón, lều [ĐỈNH]", "他头上戴着一顶黑色的棒球帽。 (Trên đầu anh ấy đội một chiếc mũ lưỡi trai màu đen.)"),
    ("封", "fēng", "lượng từ cho thư từ, email [PHONG]", "今天早上我收到了一封重要的海外客户来信。 (Sáng nay tôi đã nhận được một phong thư quan trọng từ khách hàng nước ngoài.)"),
    ("幅", "fú", "lượng từ cho tranh vẽ, bản đồ [PHÚC]", "墙上挂着一幅中国传统山水画。 (Trên tường treo một bức tranh sơn thủy truyền thống Trung Quốc.)"),
    ("架", "jià", "lượng từ cho máy bay, đàn piano [GIÁ]", "跑道上停着一架大型客运飞机。 (Trên đường băng đang đỗ một chiếc máy bay chở khách cỡ lớn.)"),
    ("艘", "sōu", "lượng từ cho tàu bè lớn, du thuyền [SƯU]", "码头边停泊着一艘豪华万吨观光游轮。 (Bên bến cảng đang neo đậu một chiếc du thuyền tham quan vạn tấn sang trọng.)"),
    ("套", "tào", "lượng từ cho bộ, căn hộ, trang phục vest [SÁO]", "我们公司在市中心租了一套现代化的办公公寓。 (Công ty chúng tôi đã thuê một căn hộ văn phòng hiện đại ở trung tâm thành phố.)"),
    ("座", "zuò", "lượng từ cho núi, tòa nhà, cây cầu [TỌA]", "江面上横跨着一座雄伟壮观的长江大桥。 (Bắc ngang qua mặt sông là một cây cầu Trường Giang hùng vĩ tráng lệ.)"),
    ("栋", "dòng", "lượng từ cho tòa nhà cao ốc [ĐỐNG]", "学校新建了一栋高科技综合实验楼。 (Nhà trường vừa xây mới một tòa nhà thí nghiệm tổng hợp công nghệ cao.)"),
    ("所", "suǒ", "lượng từ cho trường học, bệnh viện [SỞ]", "政府在山区新建立了一所希望小学。 (Chính phủ đã xây dựng mới một ngôi trường tiểu học Hy Vọng ở vùng núi.)"),
    ("台", "tái", "lượng từ cho máy móc, máy tính, tivi [THAI]", "实验室新引进了一台高精度电子显微镜。 (Phòng thí nghiệm mới nhập về một chiếc kính hiển vi điện tử độ chính xác cao.)"),
    ("滴", "dī", "lượng từ: giọt (nước, mồ hôi, nước mắt) [TÍCH]", "炎炎烈日下，他额头上流淌着大颗大颗的汗滴。 (Dưới cái nắng gay gắt, trên trán anh ấy chảy dài những giọt mồ hôi lớn.)"),
    ("堆", "duī", "lượng từ: đống, chồng bừa bộn [ĐÔI]", "办公桌上堆着一堆尚未审阅的文件材料。 (Trên bàn làm việc chất một đống tài liệu giấy tờ chưa duyệt.)"),
    ("排", "pái", "lượng từ: hàng, dãy ngay ngắn [BÀI]", "教室里摆放着整整齐齐的五排课桌椅。 (Trong lớp học kê 5 dãy bàn ghế ngay ngắn thẳng tắp.)"),
    ("群", "qún", "lượng từ: đàn, bầy, nhóm người [QUẦN]", "天空中飞过一群向南方迁徙的大雁。 (Trên bầu trời bay qua một đàn ngỗng trời đang di cư về phương nam.)"),
    ("阵", "zhèn", "lượng từ: cơn, đợt (gió, mưa, vỗ tay) [TRẬN]", "演讲结束后，全场爆发出了一阵雷鸣般的掌声。 (Sau khi bài phát biểu kết thúc, cả hội trường vang lên một tràng pháo tay như sấm.)"),
    ("批", "pī", "lượng từ: lô hàng, đợt người [PHIÊU]", "第一批出口欧洲的智能手机将于下周启运。 (Lô điện thoại thông minh đầu tiên xuất khẩu sang châu Âu sẽ được khởi vận tuần tới.)"),
    ("串", "chuàn", "lượng từ: xâu, chuỗi, xiên thịt nướng [XUYÊN]", "老板，给我来十串羊肉串和两串烤蘑菇。 (Ông chủ ơi, cho tôi 10 xiên thịt cừu nướng và 2 xiên nấm nướng.)"),
    ("盒", "hé", "lượng từ: hộp nhỏ (thuốc, phấn, bánh) [HẠP]", "药店售货员递给我一盒润喉含片。 (Nhân viên bán thuốc đưa cho tôi một hộp viên ngậm đau họng.)"),
    ("盘", "pán", "lượng từ: đĩa (đồ ăn), ván (cờ) [BÀN]", "服务员端上来了一盘香气四溢的宫保鸡丁。 (Người phục vụ bưng lên một đĩa gà xào Cung Bảo thơm nức mũi.)"),
    ("盆", "pén", "lượng từ: chậu (cây cảnh, nước) [BỒN]", "阳台上摆放着一盆盛开的兰花。 (Trên ban công đặt một chậu hoa lan đang nở rộ.)"),
    ("桶", "tǒng", "lượng từ: thùng (sơn, nước, dầu) [DŨNG]", "工人们往工地上运送了五大桶纯净饮用水。 (Các công nhân đã chuyển 5 thùng nước uống tinh khiết lớn đến công trường.)"),
    ("袋", "dài", "lượng từ: túi, bao tải [ĐẠI]", "妈妈从超市买回了一大袋东北优质大米。 (Mẹ mua từ siêu thị về một bao gạo chất lượng cao vùng Đông Bắc.)"),
    ("双", "shuāng", "lượng từ: đôi (đũa, giày, găng tay) [SONG]", "吃饭时请使用桌上摆放的那双公筷。 (Khi dùng bữa xin hãy sử dụng đôi đũa dùng chung đặt trên bàn.)"),
    ("副", "fù", "lượng từ: cặp (kính mắt, găng tay, vẻ mặt) [PHÓ]", "爷爷鼻梁上架着一副精致的金色老花镜。 (Trên sống mũi ông lão đeo một cặp kính viễn thị gọng vàng tinh xảo.)"),
    ("首", "shǒu", "lượng từ cho bài hát, bài thơ [THỦ]", "这首古诗表达了游子对故乡亲人的深切思念。 (Bài thơ cổ này thể hiện nỗi nhớ da diết của người con xa xứ về quê hương.)"),
    ("门", "mén", "lượng từ cho môn học, ngôn ngữ, kỹ năng [MÔN]", "大一新生本学期一共需要选修六门基础课程。 (Sinh viên năm nhất kỳ này cần chọn học 6 môn cơ sở.)"),
    ("场", "chǎng", "lượng từ cho trận đấu, buổi chiếu phim [TRƯỜNG]", "昨晚工体举办了一场极其精彩的足球友谊赛。 (Tối qua tại SVĐ Công Nhân đã diễn ra một trận đấu giao hữu bóng đá vô cùng kịch tính.)"),
    ("篇", "piān", "lượng từ cho bài văn, luận văn, phóng sự [THIÊN]", "这位年轻学者在国际顶尖期刊上发表了一篇论文。 (Học giả trẻ này đã xuất bản một bài báo trên tạp chí khoa học hàng đầu quốc tế.)"),
    ("堂", "táng", "lượng từ cho tiết học, buổi giảng [ĐƯỜNG]", "老教授深入浅出地为大家上了一堂生动的中国历史课。 (Vị giáo sư già đã giảng một tiết lịch sử Trung Quốc sinh động, dễ hiểu cho mọi người.)"),
    ("届", "jiè", "lượng từ: khóa, kỳ đại hội, khóa học [GIỚI]", "这是本校毕业的第二十届优秀硕士研究生。 (Đây là khóa thạc sĩ nghiên cứu sinh xuất sắc thứ 20 tốt nghiệp từ trường.)"),
    ("番", "fān", "lượng từ: hồi, lần (suy nghĩ, cố gắng) [PHIÊN]", "经过一番激烈的思想斗争，他最终下定了决心。 (Sau một hồi đấu tranh tư tưởng gay gắt, cuối cùng anh ấy đã hạ quyết tâm.)"),
    ("股", "gǔ", "lượng từ: luồng (hương thơm, sức mạnh, gió) [CỔ]", "微风吹来，空气中弥漫着一股淡淡的茉莉花香。 (Cơn gió nhẹ thổi qua, trong không khí ngập tràn một luồng hương hoa nhài thoang thoảng.)"),
    ("团", "tuán", "lượng từ: búi, cuộn (len, bông), đám lửa [ĐOÀN]", "小猫在毛毯上顽皮地玩弄着一团红色毛线。 (Chú mèo con tinh nghịch vờn một cuộn len màu đỏ trên thảm.)"),
    ("枚", "méi", "lượng từ: đồng xu, huân chương, nhẫn [MAI]", "运动员脖子上挂着一枚闪闪发光的奥运金牌。 (Trên cổ vận động viên đeo một tấm huy chương vàng Olympic sáng lấp lánh.)"),
    ("棵", "kē", "lượng từ cho cây cối thân gỗ [KHỎA]", "校门口栽种着一棵树龄上百年的古老银杏树。 (Trước cổng trường trồng một cây bạch quả cổ thụ có tuổi đời hơn trăm năm.)"),
    ("颗", "kē", "lượng từ: hạt, viên (ngọc trai, răng, sao) [KHỎA]", "天空中最亮的那颗星星就是北极星。 (Ngôi sao sáng nhất trên bầu trời đêm chính là sao Bắc Cực.)"),
    ("粒", "lì", "lượng từ: hột, hạt nhỏ (gạo, cát, muối) [LẠP]", "我们要珍惜粮食，做到碗里不剩一粒米饭。 (Chúng ta phải quý trọng lương thực, không để sót lại dù chỉ một hạt cơm trong bát.)"),
    ("支", "zhī", "lượng từ: cây (bút), bản nhạc, đội quân [CHI]", "抽屉里放着一支签字笔和两支削好的铅笔。 (Trong ngăn kéo có một cây bút ký và hai cây bút chì đã gọt sẵn.)"),
    ("管", "guǎn", "lượng từ: tuýp (kem đánh răng, thuốc mỡ) [QUẢN]", "服务员在浴室里准备好了一管薄荷牙膏。 (Người phục vụ đã chuẩn bị sẵn một tuýp kem đánh răng bạc hà trong phòng tắm.)"),
    ("壶", "hú", "lượng từ: ấm, bình (trà, cà phê, rượu) [HỒ]", "朋友聚会时，大家泡了一大壶上好的西湖龙井茶。 (Khi bạn bè tụ họp, mọi người đã pha một ấm trà Long Tỉnh Tây Hồ hảo hạng.)"),
    ("罐", "guàn", "lượng từ: lon, hũ (nước ngọt, mứt) [QUÁN]", "冰箱里冷藏着几罐冰镇可口可乐。 (Trong tủ lạnh có trữ lạnh mấy lon Coca-Cola mát rượi.)"),
    ("卷", "juǎn", "lượng từ: cuộn (giấy, phim, thảm) [QUYỂN]", "柜子里还有三卷未拆封的卫生纸。 (Trong tủ còn 3 cuộn giấy vệ sinh chưa bóc tem.)"),
    ("部", "bù", "lượng từ cho tác phẩm điện ảnh, từ điển, xe cộ [BỘ]", "导演凭借这部深刻的现实主义电影荣获国际大奖。 (Đạo diễn nhờ bộ phim hiện thực sâu sắc này đã giành giải thưởng quốc tế.)"),
    ("顿", "dùn", "lượng từ: bữa (cơm), trận (mắng, đòn) [ĐỐN]", "他们为了庆祝项目上线，在海鲜酒楼美美地吃了一顿大餐。 (Để mừng dự án ra mắt, họ đã ăn một bữa thịnh soạn tại nhà hàng hải sản.)")
]

ZH_HSK1_NEW = [
    ("睡觉", "shuìjiào", "Đi ngủ / ngủ nghỉ [Hán Việt: THỤY GIÁC]", "时间不早了，小朋友们快去睡觉吧。 (Không còn sớm nữa, các bạn nhỏ mau đi ngủ đi thôi.)"),
    ("起床", "qǐchuáng", "Thức dậy / rời khỏi giường [Hán Việt: KHỞI SÀNG]", "我每天早晨六点准时起床锻炼身体。 (Mỗi ngày tôi đều thức dậy đúng 6 giờ sáng để rèn luyện thân thể.)"),
    ("喝茶", "hēchá", "Uống trà [Hán Việt: HÁT TRÀ]", "中国人非常喜欢在饭后坐在一起喝茶聊天。 (Người Trung Quốc rất thích sau bữa ăn ngồi lại cùng nhau uống trà trò chuyện.)"),
    ("写字", "xiězì", "Viết chữ [Hán Việt: TẢ TỰ]", "老师正在黑板上认真地写汉字。 (Thầy giáo đang nắn nót viết chữ Hán trên bảng đen.)"),
    ("看书", "kànshū", "Đọc sách [Hán Việt: KHÁN THƯ]", "周末我最喜欢做的事情就是在图书馆里看书。 (Điều tôi thích làm nhất vào cuối tuần là đọc sách trong thư viện.)"),
    ("听音乐", "tīng yīnyuè", "Nghe nhạc [Hán Việt: THÍNH ÂM NHẠC]", "戴上耳机听音乐可以让人放松心情。 (Đeo tai nghe thưởng thức âm nhạc giúp người ta thư thái tâm hồn.)"),
    ("买东西", "mǎi dōngxi", "Mua đồ / mua sắm [Hán Việt: MÃI ĐÔNG TÂY]", "下午我和室友打算去附近的大超市买东西。 (Buổi chiều tôi và bạn cùng phòng dự định ra siêu thị lớn gần đây mua đồ.)"),
    ("做饭", "zuòfàn", "Nấu cơm / nấu ăn [Hán Việt: TỐ PHẠN]", "爸爸今天亲自下厨为全家人做饭。 (Hôm nay bố đích thân vào bếp nấu cơm cho cả nhà ăn.)"),
    ("学习", "xuéxí", "Học tập [Hán Việt: HỌC TẬP]", "好好学习，天天向上是我们的座右铭。 (Học tập tốt, ngày ngày tiến bộ là châm ngôn sống của chúng tôi.)"),
    ("工作", "gōngzuò", "Làm việc / công tác [Hán Việt: CÔNG TÁC]", "他在一家知名互联网公司努力工作。 (Anh ấy đang nỗ lực làm việc tại một công ty internet danh tiếng.)"),
    ("医生", "yīshēng", "Bác sĩ [Hán Việt: Y SINH]", "身体不舒服就要马上去医院看医生。 (Người thấy khó chịu thì phải đến bệnh viện khám bác sĩ ngay.)"),
    ("老师", "lǎoshī", "Thầy cô giáo [Hán Việt: LÃO SƯ]", "王老师对学生们既和蔼又严格。 (Thầy Vương đối với học sinh vừa hòa nhã vừa nghiêm khắc.)"),
    ("同学", "tóngxué", "Bạn cùng học / bạn học [Hán Việt: ĐỒNG HỌC]", "我们俩是大学四年的同班同学。 (Hai chúng tôi là bạn học cùng lớp suốt 4 năm đại học.)"),
    ("朋友", "péngyou", "Bạn bè [Hán Việt: BẰNG HỮU]", "有朋自远方来，不亦乐乎。 (Có bạn hữu từ phương xa tới thăm, chẳng vui mừng lắm sao.)"),
    ("先生", "xiānsheng", "Ông / ngài / quý ông [Hán Việt: TIÊN SINH]", "这位先生，请问您预订了几个房间？ (Thưa ngài, xin hỏi ngài đã đặt trước mấy phòng ạ?)"),
    ("小姐", "xiǎojiě", "Cô / tiểu thư [Hán Việt: TIỂU THƯ]", "服务员小姐非常热情地接待了我们。 (Cô nhân viên phục vụ đã đón tiếp chúng tôi rất nhiệt tình.)"),
    ("椅子", "yǐzi", "Cái ghế [Hán Việt: KHỶ TỬ]", "客厅里摆放着一张木质餐桌和四把椅子。 (Trong phòng khách bày một chiếc bàn ăn bằng gỗ và 4 chiếc ghế.)"),
    ("桌子", "zhuōzi", "Cái bàn [Hán Việt: TRÁC TỬ]", "请把书本和笔记本整齐地放在桌子上。 (Xin hãy xếp sách vở và sổ tay gọn gàng lên trên bàn.)"),
    ("水果", "shuǐguǒ", "Trái cây / hoa quả tươi [Hán Việt: THỦY QUẢ]", "多吃新鲜水果蔬菜有助于补充身体所需的维生素。 (Ăn nhiều hoa quả tươi giúp bổ sung lượng vitamin cần thiết cho cơ thể.)"),
    ("米饭", "mǐfàn", "Cơm trắng [Hán Việt: MỄ PHẠN]", "南方人的日常主食通常是以香喷喷的白米饭为主。 (Món ăn chính thường nhật của người miền Nam chủ yếu là cơm gạo trắng thơm phức.)"),
    ("下雨", "xiàyǔ", "Trời mưa [Hán Việt: HẠ VŨ]", "出门前记得带一把折叠伞，外面好像快要下雨了。 (Trước khi ra ngoài nhớ mang ô gấp, bên ngoài hình như sắp mưa rồi.)"),
    ("天气", "tiānqì", "Thời tiết [Hán Việt: THIÊN KHÍ]", "今天的天气晴空万里，非常适合户外郊游。 (Thời tiết hôm nay trời quang mây tạnh, rất thích hợp đi dã ngoại.)"),
    ("多少", "duōshao", "Bao nhiêu [Hán Việt: ĐA THIẾU]", "请问这本英汉词典一共多少钱？ (Xin hỏi cuốn từ điển Anh-Hán này giá bao nhiêu tiền vậy?)"),
    ("怎么", "zěnme", "Như thế nào / làm sao [Hán Việt: CHẨM MA]", "这道复杂的数学题到底怎么做？ (Câu đố toán học phức tạp này rốt cuộc phải làm thế nào?)"),
    ("名字", "míngzi", "Tên gọi / họ tên [Hán Việt: DANH TỰ]", "请在这张表格的右上角清楚写下你的真实名字。 (Xin hãy ghi rõ họ tên thật của bạn vào góc trên bên phải của biểu mẫu này.)")
]

ZH_HSK3_NEW = [
    ("热情", "rèqíng", "Nhiệt tình hiếu khách [Hán Việt: NHIỆT TÌNH]", "当地居民对待外来游客非常热情友好。 (Cư dân địa phương đối đãi với du khách phương xa vô cùng nhiệt tình thân thiện.)"),
    ("照顾", "zhàogù", "Chăm sóc chu đáo [Hán Việt: CHIẾU CỐ]", "老人在养老院得到了工作人员无微不至的细心照顾。 (Các cụ già ở viện dưỡng lão nhận được sự chăm sóc ân cần tỉ mỉ của nhân viên.)"),
    ("影响", "yǐngxiǎng", "Ảnh hưởng / tác động [Hán Việt: ẢNH HƯỞNG]", "良好的家庭教育会对孩子的终身性格产生积极影响。 (Giáo dục gia đình tốt sẽ tạo ảnh hưởng tích cực lên tính cách trọn đời của trẻ.)"),
    ("环境", "huánjìng", "Môi trường sinh hoạt [Hán Việt: HOÀN CẢNH]", "保护城市生态环境需要全社会公民共同参与。 (Bảo vệ môi trường sinh thái đô thị cần sự chung tay tham gia của toàn xã hội.)"),
    ("着急", "zháojí", "Lo lắng sốt ruột [Hán Việt: TRƯỚC CẤP]", "事情既然已经发生了，再怎么着急也于事无补。 (Chuyện đã lỡ xảy ra rồi, có sốt ruột cuống cuồng lên cũng chẳng ích gì.)"),
    ("经过", "jīngguò", "Trải qua / đi ngang qua [Hán Việt: KINH QUÁ]", "经过长达一年的刻苦攻读，他顺利通过了汉语六级考试。 (Trải qua một năm dùi mài kinh sử miệt mài, anh ấy đã vượt qua kỳ thi HSK 6.)"),
    ("解决", "jiějué", "Giải quyết dứt điểm [Hán Việt: GIẢI QUYẾT]", "我们必须坐下来开诚布公地谈谈，彻底解决分歧。 (Chúng ta phải ngồi lại nói chuyện thẳng thắn để giải quyết dứt điểm bất đồng.)"),
    ("要求", "yāoqiú", "Yêu cầu nghiêm ngặt [Hán Việt: YÊU CẦU]", "指导教授对毕业论文的学术规范要求非常严苛。 (Giáo sư hướng dẫn đưa ra những yêu cầu cực kỳ khắt khe về quy chuẩn học thuật luận văn.)"),
    ("清楚", "qīngchu", "Rõ ràng tường minh [Hán Việt: THANH SỞ]", "请把你的申请理由和期望薪资写得再清楚一些。 (Xin hãy viết rõ ràng hơn nữa lý do ứng tuyển và mức lương kỳ vọng của bạn.)"),
    ("简单", "jiǎndān", "Đơn giản dễ hiểu [Hán Việt: GIẢN ĐƠN]", "他用最通俗易懂的简单语言解释了高深的量子力学概念。 (Ông ấy đã dùng ngôn ngữ giản dị dễ hiểu nhất để giải thích khái niệm cơ học lượng tử cao siêu.)"),
    ("复杂", "fùzá", "Phức tạp rắc rối [Hán Việt: PHỨC TẠP]", "国际外交博弈局势错综复杂，充满了不确定性。 (Cục diện ngoại giao quốc tế vô cùng phức tạp đan xen và đầy bất định.)"),
    ("习惯", "xíguàn", "Thói quen tốt [Hán Việt: TẬP QUÁN]", "坚持每天晨读是提高外语口语语感的极佳习惯。 (Kiên trì đọc to vào mỗi buổi sáng là thói quen tuyệt vời để nâng cao phản xạ ngoại ngữ.)"),
    ("提高", "tígāo", "Nâng cao cải thiện [Hán Việt: ĐỀ CAO]", "多听新闻广播有助于快速提高汉语听力理解水平。 (Nghe nhiều bản tin thời sự giúp nhanh chóng nâng cao trình độ nghe hiểu tiếng Hán.)"),
    ("变化", "biànhuà", "Biến đổi đổi thay [Hán Việt: BIẾN HÓA]", "改革开放四十年来，这片热土发生了翻天覆地的巨大变化。 (Sau 40 năm cải cách mở cửa, mảnh đất này đã có những đổi thay long trời lở đất.)"),
    ("普通", "pǔtōng", "Bình thường phổ thông [Hán Việt: PHỔ THÔNG]", "只要肯付出不懈汗水，普通人也能成就不平凡的辉煌业绩。 (Chỉ cần chịu đổ mồ hôi không ngừng, người bình thường cũng có thể lập nên kỳ tích phi thường.)"),
    ("特别", "tèbié", "Đặc biệt nổi trội [Hán Việt: ĐẶC BIỆT]", "这款手工烘焙的点心风味独特，口感特别酥脆。 (Loại bánh nướng thủ công này hương vị độc đáo, ăn đặc biệt giòn tan.)"),
    ("健康", "jiànkāng", "Khỏe mạnh an khang [Hán Việt: KIỆN KHANG]", "合理膳食搭配充足规律的运动是保持身体健康的不二法门。 (Ăn uống hợp lý cùng vận động điều độ là bí quyết số một để giữ gìn sức khỏe.)"),
    ("检查", "jiǎnchá", "Kiểm tra rà soát [Hán Việt: KIỂM TRA]", "医生建议他每年去专科医院定期做一次全面的身体检查。 (Bác sĩ khuyên anh ấy mỗi năm nên đến bệnh viện chuyên khoa khám sức khỏe tổng quát định kỳ.)"),
    ("关系", "guānxi", "Mối quan hệ can hệ [Hán Việt: QUAN HỆ]", "良好和谐的同事关系能让日常职场办公氛围变得十分轻松愉快。 (Quan hệ đồng nghiệp hài hòa giúp bầu không khí làm việc trở nên thư thái vui vẻ.)"),
    ("方便", "fāngbiàn", "Thuận tiện tiện ích [Hán Việt: PHƯƠNG TIỆN]", "移动互联网支付的全面普及极大地方便了老百姓的衣食住行。 (Sự phổ cập của thanh toán di động đã tạo điều kiện vô cùng thuận tiện cho đời sống người dân.)"),
    ("突然", "tūrán", "Đột nhiên thình lình [Hán Việt: ĐỘT NHIÊN]", "会议进行到一半时，窗外突然乌云密布下起了倾盆大雨。 (Khi cuộc họp đang diễn ra một nửa, ngoài cửa sổ đột nhiên mây đen ùn ùn rồi trút mưa rào.)"),
    ("几乎", "jīhū", "Hầu như gần như [Hán Việt: KI CƠ]", "历经三年艰苦科研攻关，团队几乎攻克了所有关键技术瓶颈。 (Trải qua 3 năm nghiên cứu gian khổ, cả đội gần như đã chinh phục mọi nút thắt công nghệ.)"),
    ("奇怪", "qíguài", "Kỳ lạ khác thường [Hán Việt: KỲ QUÁI]", "这座深山老林里经常出现一些难以用常理解释的奇怪自然现象。 (Trong khu rừng già sâu thẳm này thường xuất hiện những hiện tượng tự nhiên kỳ lạ khó lý giải.)"),
    ("愿意", "yuànyì", "Sẵn lòng bằng lòng [Hán Việt: NGUYỆN Ý]", "为了实现崇高的科学梦想，科学家们愿意付出毕生的精力与心血。 (Để hiện thực hóa ước mơ khoa học, các nhà khoa học sẵn lòng cống hiến trọn đời tâm huyết.)"),
    ("满意", "mǎnyì", "Hài lòng ưng ý [Hán Việt: MÃN Ý]", "客户对本季度交付的软件产品稳定性和界面美观度表示非常满意。 (Khách hàng vô cùng hài lòng với tính ổn định và giao diện của phần mềm bàn giao kỳ này.)"),
    ("选择", "xuǎnzé", "Chọn lựa quyết định [Hán Việt: TUYỂN TRẠCH]", "面临人生的重大转折关口，每个人都需要做出深思熟虑的选择。 (Đứng trước bước ngoặt lớn của cuộc đời, mỗi người đều cần đưa ra lựa chọn chín chắn.)"),
    ("水平", "shuǐpíng", "Trình độ đẳng cấp [Hán Việt: THỦY BÌNH]", "他的小提琴演奏水平已经达到了国家专业级水准。 (Trình độ biểu diễn violin của anh ấy đã đạt tới đẳng cấp chuyên nghiệp quốc gia.)"),
    ("历史", "lìshǐ", "Lịch sử hào hùng [Hán Việt: LỊCH SỬ]", "中国是一个拥有悠久璀璨文明和五千年灿烂历史的文明古国。 (Trung Quốc là đất nước cổ kính có nền văn minh rực rỡ và 5000 năm lịch sử hào hùng.)"),
    ("文化", "wénhuà", "Văn hóa bản sắc [Hán Việt: VĂN HÓA]", "学习一门外语不仅是掌握沟通工具，更是深入理解异国文化的桥梁。 (Học ngoại ngữ không chỉ là nắm bắt công cụ giao tiếp mà còn là nhịp cầu hiểu sâu văn hóa.)"),
    ("节日", "jiérì", "Ngày lễ hội truyền thống [Hán Việt: TIẾT NHẬT]", "中秋节是中华民族阖家团圆、赏月品尝美味月饼的传统盛大节日。 (Tết Trung Thu là ngày lễ lớn truyền thống để các gia đình sum họp, ngắm trăng và ăn bánh.)"),
    ("客人", "kèrén", "Khách quý bạn hữu [Hán Việt: KHÁCH NHÂN]", "主人站在庄园大门口笑容可掬地迎接着远道而来的贵宾客人。 (Chủ nhà đứng trước cổng trang viên nở nụ cười tươi đón tiếp các vị khách quý từ xa tới.)"),
    ("邻居", "línjū", "Láng giềng hàng xóm [Hán Việt: LÂN CƯ]", "俗话说远亲不如近邻，和睦的邻居往往能在危急时刻伸出援手。 (Tục ngữ có câu bà con xa không bằng láng giềng gần, hàng xóm hòa thuận sẽ giúp đỡ nhau lúc nguy cấp.)"),
    ("校长", "xiàozhǎng", "Hiệu trưởng trường học [Hán Việt: HIỆU TRƯỞNG]", "在开学典礼上，校长发表了热情洋溢且鼓舞人心的迎新演讲。 (Tại lễ khai giảng, thầy hiệu trưởng đã có bài phát biểu chào đón nồng nhiệt và truyền cảm hứng.)"),
    ("司机", "sījī", "Bác tài xế lái xe [Hán Việt: TI CƠ]", "经验丰富的老司机熟练地驾驶着大巴车平稳穿梭在盘山公路上。 (Bác tài xế giàu kinh nghiệm điều khiển chiếc xe buýt lớn lướt êm ái trên cung đường đèo.)"),
    ("服务员", "fúwùyuán", "Nhân viên phục vụ [Hán Việt: PHỤC VỤ VIÊN]", "餐厅的服务员手脚勤快，态度温和亲切，深受顾客好评。 (Nhân viên phục vụ nhà hàng nhanh nhẹn, thái độ nhã nhặn, nhận được nhiều lời khen từ khách.)"),
    ("商店", "shāngdiàn", "Cửa hàng buôn bán [Hán Việt: THƯƠNG ĐIẾM]", "商业步行街两侧鳞次栉比地排列着各种特色文创手工艺品商店。 (Hai bên phố đi bộ thương mại san sát các cửa hàng đồ thủ công mỹ nghệ đặc sắc.)"),
    ("超市", "chāoshì", "Siêu thị tổng hợp [Hán Việt: SIÊU THỊ]", "周末社区大型生活超市里人头攒动，采购生活物资的市民络绎不绝。 (Cuối tuần ở siêu thị khu dân cư đông nghịt người dân đến mua sắm nhu yếu phẩm.)"),
    ("银行", "yínháng", "Ngân hàng tài chính [Hán Việt: NGÂN HÀNG]", "客户前往商业银行柜台办理跨境大额汇款和理财咨询业务。 (Khách hàng đến quầy ngân hàng thương mại để chuyển tiền quốc tế lớn và tư vấn tài chính.)"),
    ("机场", "jīchǎng", "Sân bay phi trường [Hán Việt: CƠ TRƯỜNG]", "国际机场新建的现代化航站楼大幅提升了旅客出入境的通关效率。 (Nhà ga quốc tế mới xây tại sân bay đã nâng cao đáng kể hiệu suất xuất nhập cảnh của hành khách.)"),
    ("车站", "chēzhàn", "Nhà ga xe buýt/xe lửa [Hán Việt: XA TRẠM]", "每逢春运返乡高峰期，火车客运车站前总是排起长龙般的队伍。 (Mỗi mùa cao điểm về quê đón Tết, trước nhà ga xe lửa luôn xếp thành hàng dài.)"),
    ("地铁", "dìtiě", "Tàu điện ngầm đô thị [Hán Việt: ĐỊA THIẾT]", "四通八达的高速地铁网络构成了现代化大都市客运通勤的主动脉。 (Mạng lưới tàu điện ngầm tốc độ cao tạo nên động mạch chính cho việc đi lại ở đại đô thị.)"),
    ("出租车", "chūzūchē", "Xe taxi [Hán Việt: XUẤT TÔ XA]", "下飞机后，旅客可以直接在专属乘车点有序排队搭乘正规出租车。 (Sau khi xuống máy bay, hành khách có thể xếp hàng đón taxi chính quy tại điểm đón.)"),
    ("自行车", "zìxíngchē", "Xe đạp công cộng [Hán Việt: TỰ HÀNH XA]", "扫码租借绿色环保的共享自行车已成为都市白领短途出行的首选。 (Quét mã thuê xe đạp công cộng thân thiện môi trường đã thành lựa chọn hàng đầu của dân văn phòng.)"),
    ("船", "chuán", "Thuyền bè vận tải [Hán Việt: THUYỀN]", "轻盈的乌篷木船在烟雨蒙蒙的江南水乡水道中缓缓摇曳前行。 (Chiếc thuyền gỗ mái chèo lướt nhẹ nhàng êm ả trên dòng nước mờ sương vùng sông nước Giang Nam.)"),
    ("行李箱", "xínglixiāng", "Vali hành lý du lịch [Hán Việt: HÀNH LÝ TƯƠNG]", "轻便结实的铝合金登机行李箱是商务出差人士不可或缺的良伴。 (Chiếc vali xách tay hợp kim nhôm bền nhẹ là người bạn đồng hành không thể thiếu khi đi công tác.)"),
    ("护照", "hùzhào", "Hộ chiếu xuất nhập cảnh [Hán Việt: HỘ CHIẾU]", "出国旅行前必须确保个人护照的有效期至少还有六个月以上。 (Trước khi đi du lịch nước ngoài phải đảm bảo hộ chiếu cá nhân còn hạn ít nhất trên 6 tháng.)"),
    ("照相机", "zhàoxiàngjī", "Máy chụp ảnh kỹ thuật số [Hán Việt: CHIẾU TƯỢNG CƠ]", "摄影师挂着专业单反照相机，定格下了大自然壮丽迷人的瞬间。 (Nhiếp ảnh gia đeo chiếc máy ảnh chuyên nghiệp bắt trọn khoảnh khắc thiên nhiên kỳ vĩ.)"),
    ("地图", "dìtú", "Bản đồ chỉ dẫn [Hán Việt: ĐỊA ĐỒ]", "智能手机上的高精度卫星导航地图极大地方便了自驾游爱好者。 (Bản đồ định vị vệ tinh chính xác trên điện thoại giúp ích rất nhiều cho người thích du lịch tự lái.)"),
    ("铅笔", "qiānbǐ", "Bút chì gỗ [Hán Việt: DUYÊN BÚT]", "初学素描绘画的学生通常先用软硬适中的木质铅笔练习打轮廓草稿。 (Học sinh mới học vẽ phác thảo thường dùng bút chì gỗ mềm vừa phải để luyện dựng hình.)"),
    ("黑板", "hēibǎn", "Bảng đen lớp học [Hán Việt: HẮC BẢN]", "老师用各色粉笔在擦拭得干干净净的黑板上写下了工整的板书。 (Thầy giáo dùng phấn màu viết bài giảng ngay ngắn lên chiếc bảng đen được lau sạch sẽ.)")
]

ZH_HSK5_NEW = [
    ("战略", "zhànlüè", "Chiến lược vĩ mô lâu dài [Hán Việt: CHIẾN LƯỢC]", "企业必须根据国际市场变动制定清晰明确的中长期发展战略。 (Doanh nghiệp phải căn cứ vào biến động thị trường quốc tế để vạch ra chiến lược dài hạn.)"),
    ("核心竞争力", "héxīn jìngzhēnglì", "Năng lực cạnh tranh cốt lõi [Hán Việt: HẠCH TÂM CẠNH TRANH LỰC]", "拥有自主研发的专利技术是科技企业立于不败之地的核心竞争力。 (Sở hữu bằng sáng chế tự nghiên cứu là năng lực cạnh tranh cốt lõi giúp DN bất bại.)"),
    ("宏观调控", "hóngguān tiáokòng", "Điều tiết vĩ mô nền kinh tế [Hán Việt: HOÀNH QUAN ĐIỀU KHỐNG]", "政府通过灵活的财政和货币政策对国民经济运行实施有效的宏观调控。 (Chính phủ điều tiết vĩ mô hiệu quả nền kinh tế bằng các chính sách tài khóa linh hoạt.)"),
    ("实体经济", "shítǐ jīngjì", "Nền kinh tế thực sản xuất [Hán Việt: THỰC THỂ KINH TẾ]", "金融体系的核心使命是为实体经济的高质量发展提供坚实有力支撑。 (Sứ mệnh cốt lõi của hệ thống tài chính là làm bệ đỡ vững chắc cho kinh tế thực.)"),
    ("转型升级", "zhuǎnxíng shēngjí", "Chuyển dịch cơ cấu và nâng cấp [Hán Việt: CHUYỂN HÌNH THĂNG CẤP]", "传统制造业必须加快数字化和智能化改造，实现全产业链转型升级。 (Ngành chế tạo truyền thống phải đẩy nhanh chuyển đổi số để nâng cấp chuỗi giá trị.)"),
    ("知识产权", "zhīshi chǎnquán", "Quyền sở hữu trí tuệ [Hán Việt: TRI THỨC SẢN QUYỀN]", "严厉打击假冒伪劣产品，依法加大对原创知识产权的司法保护力度。 (Trấn áp mạnh hàng giả hàng nhái, tăng cường bảo hộ pháp lý cho sở hữu trí tuệ.)"),
    ("生态补偿", "shēngtài bǔcháng", "Cơ chế bồi hoàn sinh thái [Hán Việt: SINH THÁI BỔ THƯỜNG]", "跨区域流域水环境保护必须健全科学合理的横向生态补偿机制。 (Bảo vệ nguồn nước liên vùng đòi hỏi hoàn thiện cơ chế chi trả bồi hoàn sinh thái.)"),
    ("绿色低碳", "lǜsè dītàn", "Xanh hóa và giảm phát thải carbon [Hán Việt: LỤC SẮC ĐÊ THAN]", "走绿色低碳循环发展道路是全人类实现可持续生存繁荣的必然抉择。 (Con đường phát triển xanh tuần hoàn phát thải thấp là tất yếu của nhân loại.)"),
    ("协同效应", "xiétóng xiàoyìng", "Hiệu ứng cộng hưởng hiệp đồng [Hán Việt: HIỆP ĐỒNG HIỆU ỨNG]", "跨国企业并购重组后充分发挥各业务板块的资源互补与协同效应。 (Sau thâu tóm sáp nhập, tập đoàn phát huy tối đa hiệu ứng cộng hưởng bổ trợ.)"),
    ("风险评估", "fēngxiǎn pínggū", "Đánh giá và thẩm định rủi ro [Hán Việt: PHONG HIỂM BÌNH CÔ]", "重大投资决策前必须委托第三方独立智库进行全面客观的风险评估。 (Trước quyết định đầu tư lớn phải thuê chuyên gia độc lập đánh giá rủi ro khách quan.)"),
    ("可行性论证", "kěxíngxìng lùnzhèng", "Luận chứng tính khả thi [Hán Việt: KHẢ HÀNH TÍNH LUẬN CHỨNG]", "经过跨学科专家的反复严谨推敲与可行性论证，跨海大桥方案终获通过。 (Qua nhiều thẩm định liên ngành, phương án xây cầu vượt biển đã được thông qua.)"),
    ("顶层设计", "dǐngcéng shèjì", "Quy hoạch và thiết kế cấp cao [Hán Việt: ĐỈNH TẰNG THIẾT KẾ]", "推进全面深化改革必须注重顶层设计与基层探索创新的有机结合。 (Cải cách toàn diện cần kết hợp hài hòa giữa quy hoạch cấp cao và sáng tạo cơ sở.)"),
    ("制度创新", "zhìdù chuàngxīn", "Đổi mới thể chế chính sách [Hán Việt: CHẾ ĐỘ SÁNG TÂN]", "自贸试验区肩负着先行先试、为全国制度创新积累成功经验的重大使命。 (Khu thương mại tự do gánh vác sứ mệnh mở đường đổi mới thể chế cho cả nước.)"),
    ("民生福祉", "mínshēng fúzhǐ", "Phúc lợi an sinh của người dân [Hán Việt: DÂN SINH PHÚC CHỈ]", "经济发展的根本目的在于不断增进人民群众的获得感、幸福感和民生福祉。 (Mục tiêu tối thượng của phát triển kinh tế là nâng cao phúc lợi an sinh người dân.)"),
    ("公共卫生", "gōnggòng wèishēng", "Hệ thống y tế dự phòng công cộng [Hán Việt: CÔNG CỘNG VỆ SINH]", "健全重大疫情应急响应体系是国家公共卫生安全治理体系的核心内容。 (Củng cố mạng lưới ứng phó dịch bệnh là trọng tâm an ninh y tế công cộng quốc gia.)"),
    ("社会保障", "shèhuì bǎozhàng", "Hệ sinh thái an sinh xã hội [Hán Việt: XÃ HỘI BẢO CHƯỚNG]", "构建覆盖全民、统筹城乡、公平统一、安全规范的可持续社会保障体系。 (Xây dựng hệ thống an sinh xã hội bao phủ toàn dân, bền vững và công bằng.)"),
    ("脱贫攻坚", "tuōpín gōngjiān", "Chiến dịch xóa đói giảm nghèo [Hán Việt: THOÁT BẦN CÔNG KIÊN]", "精准扶贫方略的全面落实打赢了人类减贫历史上规模最大的脱贫攻坚战。 (Chính sách giảm nghèo chuẩn xác đã giúp thắng lợi chiến dịch xóa nghèo lớn nhất.)"),
    ("乡村振兴", "xiāngcūn zhènxīng", "Chiến lược phục hưng nông thôn [Hán Việt: HƯƠNG THÔN CHẤN HƯNG]", "产业兴旺、生态宜居、乡风文明是实现乡村振兴宏伟蓝图的关键支柱。 (Công nghiệp phồn vinh, môi trường đáng sống là trụ cột phục hưng nông thôn.)"),
    ("城镇化率", "chéngzhènhuà lǜ", "Tỷ lệ đô thị hóa dân số [Hán Việt: THÀNH TRẤN HÓA SUẤT]", "随着工业化进程稳步推进，该国常住人口城镇化率已平稳突破百分之六十五。 (Theo đà công nghiệp hóa, tỷ lệ đô thị hóa của quốc gia này đã vượt 65%.)"),
    ("区域协调", "qūyù xiétiáo", "Phối hợp hài hòa giữa các vùng miền [Hán Việt: KHU VỰC HIỆP ĐIỀU]", "缩小东西部发展差距需要持之以恒地深化跨省区域协调互助合作机制。 (Thu hẹp khoảng cách vùng miền đòi hỏi cơ chế hợp tác điều phối Đông Tây bền bỉ.)"),
    ("文化软实力", "wénhuà ruǎnshílì", "Sức mạnh mềm văn hóa quốc gia [Hán Việt: VĂN HÓA NHUÃN THỰC LỰC]", "提炼中华优秀传统文化精神标识，向世界展现国家的文化软实力与魅力。 (Chắt lọc tinh hoa văn hóa truyền thống để tỏa sáng sức mạnh mềm trên thế giới.)"),
    ("文明互鉴", "wénmíng hùjiàn", "Giao lưu và học hỏi giữa các nền văn minh [Hán Việt: VĂN MINH HỖ GIÁM]", "坚持平等、互鉴、对话、包容的文明观，促进不同民族优秀文明互鉴共荣。 (Kiên trì bình đẳng, bao dung để các nền văn minh nhân loại cùng giao lưu học hỏi.)"),
    ("对外开放", "duìwài kāifàng", "Mở cửa hội nhập với thế giới [Hán Việt: ĐỐI NGOẠI KHAI PHÓNG]", "中国坚持以高水平对外开放打造更具吸引力的国际化一流营商投资环境。 (Kiên trì mở cửa hội nhập tầm cao để kiến tạo môi trường đầu tư kinh doanh hấp dẫn.)"),
    ("互利共赢", "hùlì gòngyíng", "Đôi bên cùng có lợi cùng thắng [Hán Việt: HỖ LỢI CỘNG DOANH]", "在平等协商基础上深化经贸合作，推动构建互利共赢的全球伙伴关系。 (Hợp tác kinh tế trên nền tảng bình đẳng hướng tới tương lai cùng thắng đôi bên.)"),
    ("命运共同体", "mìngyùn gòngtóngtǐ", "Cộng đồng chung vận mệnh nhân loại [Hán Việt: MỆNH VẬN CỘNG ĐỒNG THỂ]", "携手应对气候变暖和公共危机，积极推动构建人类命运共同体美好未来。 (Cùng chung tay đẩy lùi biến đổi khí hậu để xây dựng cộng đồng chung vận mệnh.)")
]

EXPANSIONS_ZH = [
    {"id": "6919BB56", "name": "Tiếng Trung Thương Mại & Giao Tiếp Công Sở", "cards": ZH_BUSINESS_NEW},
    {"id": "E881F443", "name": "Lượng Từ Tiếng Trung Thông Dụng", "cards": ZH_MEASURE_NEW},
    {"id": "BB783FBC", "name": "Từ Vựng HSK 1 Cốt Lõi - Tiếng Trung Sơ Cấp", "cards": ZH_HSK1_NEW},
    {"id": "2590D79A", "name": "Từ Vựng HSK 3 Chuẩn - Giao Tiếp & Luyện Thi HSKK", "cards": ZH_HSK3_NEW},
    {"id": "81339ACF", "name": "Từ Vựng HSK 5 Chinh Phục Điểm Cao - Xã Hội & Kinh Tế", "cards": ZH_HSK5_NEW}
]

def main():
    env = load_env()
    token, _, _ = login(env.get('PUBLISHER_EMAIL'), env.get('PUBLISHER_PASSWORD'), API_BASE)
    headers = {'Authorization': f'Bearer {token}', 'Content-Type': 'application/json'}
    registry = load_registry()

    for item in EXPANSIONS_ZH:
        deck_id = item["id"]
        deck_name = item["name"]
        new_cards_raw = item["cards"]
        
        print(f"\n[*] Đang mở rộng deck tiếng Trung: '{deck_name}' ({deck_id})...")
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
                
        lang_idx = registry.get('vocabulary_index', {}).setdefault('zh', {})
        for w in all_fronts:
            if w not in lang_idx:
                lang_idx[w] = []
            if deck_name not in lang_idx[w]:
                lang_idx[w].append(deck_name)

    save_registry(registry)
    update_markdown_catalog(registry)
    print("\n[🎉 HOÀN TẤT MỞ RỘNG TOÀN BỘ 5 DECK TIẾNG TRUNG LÊN 100 THẺ]")

if __name__ == "__main__":
    main()
