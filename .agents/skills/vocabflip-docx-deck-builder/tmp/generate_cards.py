import json

input_file = r'D:\Dev\NodeJS\alpha-studio\tools\vocabflip\.claude\skills\vocabflip-docx-deck-builder\tmp\n3_kanji_chunk_0.json'
output_file = r'D:\Dev\NodeJS\alpha-studio\tools\vocabflip\.claude\skills\vocabflip-docx-deck-builder\tmp\n3_kanji_chunk_0_out.json'

examples_dict = {
    "王": "この国の王様はとても優しい人です。(Vị vua của đất nước này là một người rất hiền lành.)",
    "貝": "海辺で綺麗な貝殻を拾いました。(Tôi đã nhặt được vỏ sò đẹp ở bờ biển.)",
    "玉": "彼女は水玉模様のドレスを着ています。(Cô ấy đang mặc chiếc váy họa tiết chấm bi.)",
    "糸": "冬に向けて毛糸でセーターを編んでいます。(Tôi đang đan áo len bằng sợi len cho mùa đông.)",
    "石": "道に落ちている石につまずいてしまった。(Tôi đã vấp phải hòn đá rơi trên đường.)",
    "草": "庭に雑草がたくさん生えている。(Trong vườn mọc rất nhiều cỏ dại.)",
    "竹": "あの竹林を歩くと、とても涼しいです。(Đi bộ qua rừng tre đó thì rất mát mẻ.)",
    "虫": "甘いものを食べすぎると虫歯になりますよ。(Nếu ăn quá nhiều đồ ngọt thì sẽ bị sâu răng đấy.)",
    "羽": "鳥が羽を広げて空へ飛んでいった。(Chú chim dang rộng đôi cánh và bay lên trời.)",
    "雲": "空に黒い雨雲が広がってきた。(Đám mây đen mang mưa đã lan rộng trên bầu trời.)",
    "園": "週末は家族と一緒に動物園へ行きます。(Cuối tuần tôi sẽ đi sở thú cùng gia đình.)",
    "科": "大学でコンピューター科学を専攻しています。(Tôi đang chuyên tu khoa học máy tính ở trường đại học.)",
    "絵": "美術館で有名な絵画を鑑賞した。(Tôi đã thưởng thức những bức tranh nổi tiếng ở bảo tàng mỹ thuật.)",
    "角": "この三角形の角度を計算してください。(Hãy tính góc của hình tam giác này.)",
    "活": "日本での生活にはもう慣れましたか。(Bạn đã quen với cuộc sống ở Nhật chưa?)",
    "換": "不良品だったので、新しいものと交換してもらった。(Vì là hàng lỗi nên tôi đã được đổi lấy cái mới.)",
    "丸": "この薬は丸い形をしています。(Viên thuốc này có hình tròn.)",
    "岩": "登山中に大きな岩石を見つけた。(Trong lúc leo núi tôi đã tìm thấy một tảng đá lớn.)",
    "記": "毎晩、寝る前に日記を書いています。(Mỗi tối, tôi đều viết nhật ký trước khi đi ngủ.)",
    "形": "プレゼントを可愛い人形の形に包んだ。(Tôi đã gói món quà thành hình búp bê dễ thương.)",
    "原": "事故の原因について警察が調べています。(Cảnh sát đang điều tra về nguyên nhân của vụ tai nạn.)",
    "戸": "台所の戸棚からお皿を出してください。(Hãy lấy đĩa ra từ tủ bếp.)",
    "黄": "秋になると、葉が黄金色に変わります。(Vào mùa thu, lá cây chuyển sang màu vàng óng.)",
    "交": "最近、この交差点で交通事故がよく起きます。(Gần đây, tại ngã tư này thường xuyên xảy ra tai nạn giao thông.)",
    "公": "休日は近くの公園で子供と遊びます。(Ngày nghỉ tôi chơi với con ở công viên gần nhà.)",
    "谷": "深い谷底には美しい川が流れている。(Dưới đáy thung lũng sâu có một dòng sông tuyệt đẹp chảy qua.)",
    "細": "細かいお金がなかったので、千円札を出した。(Vì không có tiền lẻ nên tôi đã đưa tờ một nghìn yên.)",
    "才": "彼は音楽の才能に恵まれている。(Anh ấy được ban phú cho tài năng âm nhạc.)",
    "算": "買い物の後で、きちんとお金を計算した。(Sau khi mua sắm, tôi đã tính toán tiền bạc cẩn thận.)",
    "寺": "京都には古いお寺がたくさんあります。(Ở Kyoto có rất nhiều ngôi chùa cổ.)",
    "数": "電話番号の数字を間違えて入力してしまった。(Tôi đã nhập nhầm các con số của số điện thoại.)",
    "星": "夜空にたくさんの流れ星が見えた。(Tôi đã nhìn thấy rất nhiều sao băng trên bầu trời đêm.)",
    "晴": "明日は晴天になるそうです。(Nghe nói ngày mai trời sẽ nắng đẹp.)",
    "雪": "明日は大雪が降る予報が出ています。(Có dự báo ngày mai sẽ có tuyết rơi dày.)",
    "線": "定規を使って、紙に直線を引いた。(Tôi đã dùng thước kẻ để vẽ một đường thẳng trên giấy.)",
    "船": "船長が船の出発を指示した。(Thuyền trưởng đã chỉ thị cho tàu xuất phát.)",
    "組": "今夜、面白いテレビ番組が放送されます。(Tối nay sẽ phát sóng một chương trình truyền hình thú vị.)",
    "直": "社長と直接話す機会がありました。(Tôi đã có cơ hội nói chuyện trực tiếp với giám đốc.)",
    "点": "テストで満点を取ることができました。(Tôi đã lấy được điểm tối đa trong bài kiểm tra.)",
    "当": "あのニュースは本当だと思いますか。(Bạn có nghĩ tin tức đó là sự thật không?)",
    "内": "駅の案内所で地図をもらいました。(Tôi đã nhận được bản đồ ở quầy hướng dẫn của nhà ga.)",
    "馬": "週末に牧場で乗馬を楽しみました。(Cuối tuần tôi đã tận hưởng việc cưỡi ngựa ở trang trại.)",
    "麦": "パンを作るために小麦粉を買ってきた。(Tôi đã mua bột mì về để làm bánh mì.)",
    "番": "自分の電話番号を紙に書いて渡した。(Tôi đã viết số điện thoại của mình ra giấy và đưa cho họ.)",
    "米": "新米はとても美味しくて香りが良いです。(Gạo mới rất ngon và có mùi thơm.)",
    "鳴": "突然、誰かの悲鳴が聞こえました。(Đột nhiên tôi nghe thấy tiếng la hét của ai đó.)",
    "毛": "冬は寒いので、毛布をかけて寝ます。(Vì mùa đông lạnh nên tôi đắp chăn len để ngủ.)",
    "委": "彼はクラスの委員長に選ばれました。(Anh ấy đã được bầu làm lớp trưởng.)",
    "育": "子供の教育にはお金がかかります。(Việc giáo dục trẻ em tốn rất nhiều tiền.)",
    "泳": "夏休みには毎日プールで水泳をしました。(Vào kỳ nghỉ hè, tôi đã đi bơi ở hồ bơi mỗi ngày.)"
}

with open(input_file, 'r', encoding='utf-8') as f:
    data = json.load(f)

output_data = []
for item in data:
    kanji = item['front']
    example = examples_dict.get(kanji, f"この文は{kanji}を含みます。(Câu này chứa chữ {kanji}.)")
    
    card = {
        "front": item['front'],
        "front_phonetic": item['front_phonetic'],
        "back": item['back'],
        "examples": [example],
        "tags": ["jlpt-n3", "kanji"]
    }
    output_data.append(card)

with open(output_file, 'w', encoding='utf-8') as f:
    json.dump(output_data, f, ensure_ascii=False, indent=2)

print("Generated output file.")
