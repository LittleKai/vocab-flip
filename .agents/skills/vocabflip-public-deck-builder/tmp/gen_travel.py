import json

data = {
  "name": "Tiếng Trung Du Lịch & Mua Sắm Thực Tế",
  "description": "80 mẫu câu bỏ túi giúp bạn tự tin du lịch, mua sắm và mặc cả bằng tiếng Trung như người bản xứ.",
  "language": "zh",
  "front_fields": ["word", "phonetic"],
  "back_fields": ["meaning", "example"],
  "image_display_mode": "none",
  "image_path": None,
  "category": "travel",
  "tags": ["travel", "chinese", "shopping", "conversation"],
  "cards": []
}

phrases = [
    # Mua sắm & Mặc cả
    ("多少钱？", "Duōshǎo qián?", "Bao nhiêu tiền? - Dùng để hỏi giá cả.", "这个多少钱？ (Cái này bao nhiêu tiền?)"),
    ("太贵了！", "Tài guì le!", "Đắt quá! - Câu cửa miệng khi bắt đầu mặc cả.", "太贵了，便宜一点吧。 (Đắt quá, rẻ một chút đi.)"),
    ("便宜一点可以吗？", "Piányí yīdiǎn kěyǐ ma?", "Rẻ một chút được không?", "老板，便宜一点可以吗？ (Ông chủ, rẻ chút được không?)"),
    ("最低多少钱？", "Zuìdī duōshǎo qián?", "Giá thấp nhất là bao nhiêu?", "给个实价，最低多少钱？ (Cho giá thực tế đi, thấp nhất bao nhiêu?)"),
    ("我不要了。", "Wǒ bù yào le.", "Tôi không lấy nữa. - Mẹo bỏ đi để người bán giảm giá.", "太贵了，我不要了。 (Đắt quá, tôi không mua nữa.)"),
    ("可以试穿吗？", "Kěyǐ shìchuān ma?", "Có thể mặc thử không?", "这件衣服可以试穿吗？ (Bộ quần áo này có thể thử không?)"),
    ("有大一点的吗？", "Yǒu dà yīdiǎn de ma?", "Có cái lớn hơn chút không?", "太小了，有大一点的吗？ (Nhỏ quá, có cái to hơn không?)"),
    ("有小一点的吗？", "Yǒu xiǎo yīdiǎn de ma?", "Có cái nhỏ hơn chút không?", "这件太大了，有小一点的吗？ (Cái này to quá, có cái nhỏ hơn không?)"),
    ("有没有别的颜色？", "Yǒu méiyǒu bié de yánsè?", "Có màu khác không?", "这个颜色我不喜欢，有没有别的颜色？ (Tôi không thích màu này, có màu khác không?)"),
    ("我要买这个。", "Wǒ yào mǎi zhège.", "Tôi muốn mua cái này.", "我要买这个，请帮我包起来。 (Tôi mua cái này, phiền bạn gói lại giúp.)"),
    ("可以刷卡吗？", "Kěyǐ shuākǎ ma?", "Có thể quẹt thẻ không?", "这里可以刷卡吗？ (Ở đây có quẹt thẻ được không?)"),
    ("我用支付宝/微信。", "Wǒ yòng Zhīfùbǎo/Wēixìn.", "Tôi dùng Alipay/WeChat Pay. - Rất phổ biến tại TQ.", "我扫你吧，我用支付宝。 (Để tôi quét bạn, tôi dùng Alipay.)"),
    ("给我发票。", "Gěi wǒ fāpiào.", "Cho tôi hóa đơn.", "麻烦给我开张发票。 (Phiền bạn xuất hóa đơn cho tôi.)"),
    ("包装一下。", "Bāozhuāng yīxià.", "Gói lại giúp tôi.", "这是送人的，请包装一下。 (Cái này tặng người khác, vui lòng gói lại.)"),
    ("打折吗？", "Dǎzhé ma?", "Có giảm giá không?", "今天有打折吗？ (Hôm nay có giảm giá không?)"),
    ("买一送一吗？", "Mǎi yī sòng yī ma?", "Có mua một tặng một không?", "这个牌子现在买一送一吗？ (Nhãn hiệu này giờ mua 1 tặng 1 à?)"),
    ("算便宜点吧。", "Suàn piányí diǎn ba.", "Tính rẻ chút đi.", "我买得多，算便宜点吧。 (Tôi mua nhiều, tính rẻ chút đi.)"),
    ("能退换吗？", "Néng tuìhuàn ma?", "Có thể đổi trả không?", "如果大小不合适能退换吗？ (Nếu kích cỡ không vừa có được đổi trả không?)"),

    # Hỏi đường
    ("请问，去...怎么走？", "Qǐngwèn, qù... zěnme zǒu?", "Xin hỏi, đi đến... đi như thế nào?", "请问，去地铁站怎么走？ (Xin hỏi đến trạm tàu điện ngầm đi thế nào?)"),
    ("地铁站在哪里？", "Dìtiě zhàn zài nǎlǐ?", "Trạm tàu điện ngầm ở đâu?", "请问最近的地铁站在哪里？ (Xin hỏi trạm tàu điện gần nhất ở đâu?)"),
    ("洗手间在哪里？", "Xǐshǒujiān zài nǎlǐ?", "Nhà vệ sinh ở đâu?", "不好意思，洗手间在哪里？ (Xin lỗi, nhà vệ sinh ở đâu?)"),
    ("一直走。", "Yīzhí zǒu.", "Đi thẳng.", "顺着这条路一直走。 (Cứ đi thẳng theo con đường này.)"),
    ("向左转 / 向右转。", "Xiàng zuǒ zhuǎn / xiàng yòu zhuǎn.", "Rẽ trái / Rẽ phải.", "到前面的路口向右转。 (Đến ngã tư phía trước thì rẽ phải.)"),
    ("离这里远吗？", "Lí zhèlǐ yuǎn ma?", "Cách đây xa không?", "故宫离这里远吗？ (Cố Cung cách đây xa không?)"),
    ("走路要多久？", "Zǒulù yào duōjiǔ?", "Đi bộ mất bao lâu?", "从这里走路要多久？ (Từ đây đi bộ mất bao lâu?)"),
    ("我在哪里？", "Wǒ zài nǎlǐ?", "Tôi đang ở đâu?", "我迷路了，请问我在哪里？ (Tôi lạc đường rồi, xin hỏi tôi đang ở đâu?)"),
    ("地图", "Dìtú", "Bản đồ", "你可以给我看地图吗？ (Bạn có thể cho tôi xem bản đồ không?)"),
    ("请帮我叫一辆出租车。", "Qǐng bāng wǒ jiào yī liàng chūzūchē.", "Xin gọi giúp tôi một chiếc taxi.", "我赶时间，请帮我叫一辆出租车。 (Tôi đang vội, gọi giúp 1 chiếc taxi.)"),
    ("我要去这个地址。", "Wǒ yào qù zhège dìzhǐ.", "Tôi muốn đến địa chỉ này. - Đưa cho tài xế xem.", "师傅，我要去这个地址。 (Bác tài, tôi muốn đến địa chỉ này.)"),
    ("到了叫我一声。", "Dào le jiào wǒ yī shēng.", "Đến nơi thì gọi tôi một tiếng.", "师傅，到了叫我一声，谢谢。 (Bác tài, đến nơi gọi tôi với, cảm ơn.)"),
    ("在这里停。", "Zài zhèlǐ tíng.", "Dừng ở đây.", "就在这里停吧。 (Dừng ngay tại đây đi.)"),
    ("火车站", "Huǒchēzhàn", "Ga tàu hỏa", "我要去火车站买票。 (Tôi muốn đến ga tàu mua vé.)"),
    ("飞机场", "Fēijīchǎng", "Sân bay", "去飞机场要多少时间？ (Đến sân bay mất bao lâu?)"),
    ("迷路了", "Mílù le", "Lạc đường rồi", "我好像迷路了。 (Hình như tôi lạc đường rồi.)"),
    ("怎么去市中心？", "Zěnme qù shì zhōngxīn?", "Làm sao đi đến trung tâm thành phố?", "请问怎么去市中心？ (Xin hỏi làm sao đến trung tâm thành phố?)"),
    ("可以带我去吗？", "Kěyǐ dài wǒ qù ma?", "Có thể dẫn tôi đi không?", "我找不到路，可以带我去吗？ (Tôi không tìm thấy đường, có thể dẫn tôi đi không?)"),

    # Đặt phòng & Khách sạn
    ("我要订房间。", "Wǒ yào dìng fángjiān.", "Tôi muốn đặt phòng.", "你好，我要订一间双人房。 (Xin chào, tôi muốn đặt một phòng đôi.)"),
    ("我有预订。", "Wǒ yǒu yùdìng.", "Tôi đã đặt trước.", "我姓阮，我有预订。 (Tôi họ Nguyễn, tôi đã đặt trước.)"),
    ("这是我的护照。", "Zhè shì wǒ de hùzhào.", "Đây là hộ chiếu của tôi.", "入住办理，这是我的护照。 (Làm thủ tục nhận phòng, đây là hộ chiếu của tôi.)"),
    ("押金多少？", "Yājīn duōshǎo?", "Tiền cọc bao nhiêu?", "请问押金多少？可以刷卡吗？ (Xin hỏi tiền cọc bao nhiêu? Quẹt thẻ được không?)"),
    ("什么时候退房？", "Shénme shíhòu tuìfáng?", "Khi nào trả phòng?", "明天什么时候退房？ (Ngày mai lúc mấy giờ trả phòng?)"),
    ("含早餐吗？", "Hán zǎocān ma?", "Có bao gồm bữa sáng không?", "房费含早餐吗？ (Tiền phòng có gồm bữa sáng không?)"),
    ("早餐几点开始？", "Zǎocān jǐ diǎn kāishǐ?", "Bữa sáng bắt đầu lúc mấy giờ?", "请问明天的早餐几点开始？ (Xin hỏi sáng mai ăn sáng từ mấy giờ?)"),
    ("Wi-Fi密码是多少？", "Wi-Fi mìmǎ shì duōshǎo?", "Mật khẩu Wi-Fi là gì?", "你好，房间的Wi-Fi密码是多少？ (Xin chào, mật khẩu wifi phòng là gì?)"),
    ("空调坏了。", "Kōngtiáo huài le.", "Điều hòa hỏng rồi.", "我房间的空调坏了，请派人来看一下。 (Điều hòa phòng tôi hỏng rồi, cho người lên xem giúp.)"),
    ("没有热水。", "Méiyǒu rèshuǐ.", "Không có nước nóng.", "洗澡没有热水，怎么办？ (Tắm không có nước nóng, làm sao đây?)"),
    ("可以给我换一个房间吗？", "Kěyǐ gěi wǒ huàn yīgè fángjiān ma?", "Có thể đổi phòng cho tôi không?", "太吵了，可以给我换一个房间吗？ (Ồn quá, đổi phòng cho tôi được không?)"),
    ("帮我拿行李。", "Bāng wǒ ná xínglǐ.", "Giúp tôi mang hành lý.", "请帮我把行李拿上去。 (Làm ơn mang hành lý lên giúp tôi.)"),
    ("退房。", "Tuìfáng.", "Trả phòng.", "你好，我要退房。 (Xin chào, tôi muốn trả phòng.)"),
    ("可以寄存行李吗？", "Kěyǐ jìcún xínglǐ ma?", "Có thể gửi hành lý lại không?", "我下午再走，可以寄存行李吗？ (Chiều tôi mới đi, có thể gửi hành lý lại không?)"),
    ("叫醒服务", "Jiàoxǐng fúwù", "Dịch vụ báo thức", "我需要明天早上六点的叫醒服务。 (Tôi cần báo thức lúc 6h sáng mai.)"),
    ("毛巾", "Máojīn", "Khăn tắm", "请给我换一下毛巾。 (Xin đổi cho tôi khăn tắm.)"),
    ("房卡", "Fángkǎ", "Thẻ phòng", "我的房卡不见了。 (Thẻ phòng của tôi bị mất rồi.)"),

    # Ăn uống & Gọi món
    ("服务员，点菜！", "Fúwùyuán, diǎncài!", "Phục vụ, gọi món!", "服务员，麻烦点菜！ (Phục vụ, phiền bạn cho gọi món!)"),
    ("菜单", "Càidān", "Thực đơn", "请给我看一下菜单。 (Cho tôi xem thực đơn một chút.)"),
    ("有英文菜单吗？", "Yǒu Yīngwén càidān ma?", "Có thực đơn tiếng Anh không?", "不好意思，有英文菜单吗？ (Xin lỗi, có thực đơn tiếng Anh không?)"),
    ("有什么推荐的吗？", "Yǒu shénme tuījiàn de ma?", "Có món nào gợi ý không?", "你们店有什么推荐的特色菜吗？ (Quán bạn có món đặc sản nào giới thiệu không?)"),
    ("我要这个。", "Wǒ yào zhège.", "Tôi muốn cái này. - Chỉ vào menu.", "我要这个，还有这个。 (Tôi lấy món này, và món này nữa.)"),
    ("不要辣。", "Bù yào là.", "Không ăn cay.", "我吃不了辣，请不要放辣椒。 (Tôi không ăn được cay, vui lòng không cho ớt.)"),
    ("微辣。", "Wēilà.", "Cay ít.", "这个菜微辣就可以了。 (Món này cay ít là được rồi.)"),
    ("不要香菜。", "Bù yào xiāngcài.", "Không cho rau mùi (ngò rí).", "我不要香菜，谢谢。 (Tôi không lấy rau mùi, cảm ơn.)"),
    ("买单！", "Mǎidān!", "Thanh toán!", "服务员，买单！ (Phục vụ, tính tiền!)"),
    ("打包。", "Dǎbāo.", "Gói mang về.", "这些菜帮我打包，谢谢。 (Mấy món này gói mang về giúp tôi, cảm ơn.)"),
    ("干杯！", "Gānbēi!", "Cạn ly!", "为了我们的友谊，干杯！ (Vì tình bạn chúng ta, cạn ly!)"),
    ("好吃！", "Hǎochī!", "Ngon!", "这个真的很好吃！ (Cái này thực sự rất ngon!)"),
    ("水", "Shuǐ", "Nước", "给我一杯冰水，谢谢。 (Cho tôi một cốc nước đá, cảm ơn.)"),
    ("米饭", "Mǐfàn", "Cơm trắng", "再来两碗米饭。 (Cho thêm hai bát cơm.)"),
    ("筷子", "Kuàizi", "Đũa", "麻烦给我一双筷子。 (Phiền bạn lấy giúp tôi đôi đũa.)"),
    ("买单，一共多少钱？", "Mǎidān, yīgòng duōshǎo qián?", "Thanh toán, tổng cộng bao nhiêu tiền?", "买单，请问一共多少钱？ (Tính tiền, xin hỏi tổng bao nhiêu?)"),
    ("过敏", "Guòmǐn", "Dị ứng", "我对海鲜过敏。 (Tôi bị dị ứng hải sản.)"),
    ("少冰", "Shǎobīng", "Ít đá", "我要一杯奶茶，少冰。 (Cho tôi một ly trà sữa, ít đá.)"),

    # Giao tiếp cơ bản khác
    ("你好", "Nǐ hǎo", "Xin chào", "你好，很高兴认识你。 (Xin chào, rất vui được biết bạn.)"),
    ("谢谢", "Xièxiè", "Cảm ơn", "谢谢你的帮助。 (Cảm ơn sự giúp đỡ của bạn.)"),
    ("不客气", "Bù kèqì", "Không có chi", "谢谢！- 不客气。 (Cảm ơn! - Không có chi.)"),
    ("对不起", "Duìbùqǐ", "Xin lỗi", "对不起，我迟到了。 (Xin lỗi, tôi đến muộn.)"),
    ("没关系", "Méi guānxì", "Không sao", "对不起。- 没关系。 (Xin lỗi. - Không sao đâu.)"),
    ("再见", "Zàijiàn", "Tạm biệt", "明天见，再见！ (Ngày mai gặp nhé, tạm biệt!)"),
    ("我听不懂。", "Wǒ tīng bù dǒng.", "Tôi nghe không hiểu.", "对不起，我听不懂。 (Xin lỗi, tôi nghe không hiểu.)"),
    ("你会说英文吗？", "Nǐ huì shuō Yīngwén ma?", "Bạn có biết nói tiếng Anh không?", "请问你会说英文吗？ (Xin hỏi bạn có nói tiếng Anh không?)"),
    ("请说慢一点。", "Qǐng shuō màn yīdiǎn.", "Xin nói chậm một chút.", "我听不懂，请说慢一点。 (Tôi nghe không hiểu, xin hãy nói chậm lại.)"),
    ("请写下来。", "Qǐng xiě xiàlái.", "Xin hãy viết ra.", "你可以帮我写下来吗？ (Bạn có thể viết ra giúp tôi không?)"),
    ("救命！", "Jiùmìng!", "Cứu với!", "救命啊！有人抢劫！ (Cứu với! Có người cướp!)"),
    ("警察局", "Jǐngchájú", "Đồn cảnh sát", "请问警察局在哪里？ (Xin hỏi đồn cảnh sát ở đâu?)"),
    ("医院", "Yīyuàn", "Bệnh viện", "我生病了，要去医院。 (Tôi ốm rồi, phải đi bệnh viện.)"),
    ("小心！", "Xiǎoxīn!", "Cẩn thận!", "小心路滑！ (Cẩn thận đường trơn!)"),
    ("我需要帮助。", "Wǒ xūyào bāngzhù.", "Tôi cần giúp đỡ.", "对不起，我需要帮助。 (Xin lỗi, tôi cần giúp đỡ.)"),
    ("中国很美。", "Zhōngguó hěn měi.", "Trung Quốc rất đẹp.", "我觉得中国很美。 (Tôi thấy Trung Quốc rất đẹp.)"),
    ("早上好", "Zǎoshang hǎo", "Chào buổi sáng", "大家早上好！ (Chào buổi sáng mọi người!)"),
    ("晚安", "Wǎn'ān", "Chúc ngủ ngon", "太晚了，我要睡了，晚安。 (Muộn quá, tôi phải ngủ đây, ngủ ngon.)")
]

for p in phrases:
    data["cards"].append({
        "front": p[0],
        "front_phonetic": p[1],
        "back": p[2],
        "examples": p[3]
    })

with open(r'D:\Dev\NodeJS\alpha-studio\tools\vocabflip\.claude\skills\vocabflip-public-deck-builder\tmp\travel_chinese_shopping.json', 'w', encoding='utf-8') as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print(f"Generated {len(data['cards'])} cards")
