import json

kanji_examples = {
    "悪": "人の悪口を言わないでください。(Xin đừng nói xấu người khác.)",
    "暗": "暗証番号を忘れてしまいました。(Tôi đã quên mất mã số bí mật.)",
    "医": "私は医者になりたいです。(Tôi muốn trở thành bác sĩ.)",
    "意": "この言葉の意味が分かりません。(Tôi không hiểu ý nghĩa của từ này.)",
    "以": "これ以上の説明は必要ありません。(Không cần giải thích thêm nữa.)",
    "引": "この店は学生割引があります。(Cửa hàng này có giảm giá cho học sinh.)",
    "院": "明日、病院へ行きます。(Ngày mai, tôi sẽ đến bệnh viện.)",
    "員": "兄は会社員です。(Anh trai tôi là nhân viên văn phòng.)",
    "運": "彼は車の運転が上手です。(Anh ấy lái xe rất giỏi.)",
    "英": "私は英語を勉強しています。(Tôi đang học tiếng Anh.)",
    "映": "週末に映画を見に行きます。(Cuối tuần tôi sẽ đi xem phim.)",
    "遠": "遠慮しないで食べてください。(Xin đừng ngại, hãy ăn đi.)",
    "屋": "私の部屋はとても狭いです。(Căn phòng của tôi rất hẹp.)",
    "音": "音楽を聞くのが好きです。(Tôi thích nghe nhạc.)",
    "歌": "彼女は有名な歌手です。(Cô ấy là một ca sĩ nổi tiếng.)",
    "夏": "夏休みに海へ行きたいです。(Tôi muốn đi biển vào kỳ nghỉ hè.)",
    "家": "家族は4人です。(Gia đình tôi có 4 người.)",
    "画": "旅行の計画を立てましょう。(Hãy cùng lập kế hoạch cho chuyến đi.)",
    "海": "将来、海外で働きたいです。(Tương lai tôi muốn làm việc ở nước ngoài.)",
    "回": "今回のテストは難しかったです。(Bài kiểm tra lần này rất khó.)",
    "開": "この店は午前10時に開店します。(Cửa hàng này mở cửa vào lúc 10 giờ sáng.)",
    "界": "世界中を旅行したいです。(Tôi muốn đi du lịch vòng quanh thế giới.)",
    "楽": "ピアノは難しい楽器です。(Piano là một nhạc cụ khó.)",
    "館": "図書館で本を借ります。(Tôi mượn sách ở thư viện.)",
    "漢": "漢字を書くのは難しいです。(Viết chữ Hán rất khó.)",
    "寒": "寒気がするので、風邪かもしれません。(Tôi thấy ớn lạnh, có lẽ bị cảm rồi.)",
    "顔": "今日は顔色がいいですね。(Hôm nay sắc mặt bạn tốt nhỉ.)",
    "帰": "来月、ベトナムへ帰国します。(Tháng sau tôi sẽ về nước Việt Nam.)",
    "起": "私は毎朝、早起きをします。(Tôi thức dậy sớm mỗi sáng.)",
    "究": "大学で歴史を研究しています。(Tôi đang nghiên cứu lịch sử ở trường đại học.)",
    "急": "急行電車に乗ります。(Tôi sẽ lên tàu tốc hành.)",
    "牛": "晩ご飯は牛肉を食べました。(Bữa tối tôi đã ăn thịt bò.)",
    "去": "去年、日本へ来ました。(Tôi đã đến Nhật vào năm ngoái.)",
    "強": "毎日、日本語を勉強しています。(Tôi học tiếng Nhật mỗi ngày.)",
    "教": "教室に学生がいます。(Có học sinh ở trong lớp học.)",
    "京": "東京は日本の首都です。(Tokyo là thủ đô của Nhật Bản.)",
    "業": "8時から授業が始まります。(Lớp học bắt đầu từ 8 giờ.)",
    "近": "近所にスーパーがあります。(Có một siêu thị ở khu vực lân cận.)",
    "銀": "銀行でお金をおろします。(Tôi rút tiền ở ngân hàng.)",
    "区": "区役所で手続きをします。(Tôi làm thủ tục ở ủy ban quận.)",
    "計": "新しい時計を買いました。(Tôi đã mua một chiếc đồng hồ mới.)",
    "兄": "兄弟は何人ですか。(Bạn có bao nhiêu anh em?)",
    "軽": "喫茶店で軽食をとります。(Tôi ăn nhẹ ở quán cà phê.)",
    "犬": "秋田犬は日本の有名な犬です。(Chó Akita là loài chó nổi tiếng của Nhật Bản.)",
    "研": "日本の文化について研究しています。(Tôi đang nghiên cứu về văn hóa Nhật Bản.)",
    "県": "私は山口県に住んでいます。(Tôi đang sống ở tỉnh Yamaguchi.)",
    "建": "この建物はとても古いです。(Tòa nhà này rất cũ.)",
    "験": "明日、日本語の試験があります。(Ngày mai có bài kiểm tra tiếng Nhật.)",
    "元": "お母さんはお元気ですか。(Mẹ bạn có khỏe không?)",
    "工": "父は工場で働いています。(Bố tôi làm việc ở nhà máy.)",
    "広": "雑誌の広告を見ました。(Tôi đã xem quảng cáo trên tạp chí.)",
    "考": "この本を参考にしてください。(Hãy tham khảo cuốn sách này.)",
    "光": "京都へ観光に行きました。(Tôi đã đi tham quan Kyoto.)",
    "好": "私の大好物は寿司です。(Món ăn yêu thích của tôi là sushi.)",
    "合": "テニスの試合に勝ちました。(Tôi đã thắng trận đấu tennis.)",
    "黒": "先生が黒板に字を書きます。(Thầy giáo viết chữ lên bảng đen.)",
    "菜": "毎日、野菜をたくさん食べます。(Mỗi ngày tôi ăn rất nhiều rau.)",
    "作": "日本語で作文を書きました。(Tôi đã viết bài văn bằng tiếng Nhật.)",
    "産": "友達にお土産を買いました。(Tôi đã mua quà lưu niệm cho bạn bè.)",
    "紙": "家族に手紙を送ります。(Tôi gửi thư cho gia đình.)",
    "思": "日本の旅行はいい思い出です。(Chuyến du lịch Nhật Bản là một kỷ niệm đẹp.)"
}

input_path = r"D:\Dev\NodeJS\alpha-studio\tools\vocabflip\.claude\skills\vocabflip-docx-deck-builder\tmp\n4_kanji_chunk_0.json"
output_path = r"D:\Dev\NodeJS\alpha-studio\tools\vocabflip\.claude\skills\vocabflip-docx-deck-builder\tmp\n4_kanji_chunk_0_out.json"

with open(input_path, "r", encoding="utf-8") as f:
    data = json.load(f)

for item in data:
    k = item["front"]
    example = kanji_examples.get(k, f"{k}の言葉。(Từ của {k}.)")
    item["examples"] = [example]
    item["tags"] = ["jlpt-n4", "kanji"]

with open(output_path, "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print("Done")
