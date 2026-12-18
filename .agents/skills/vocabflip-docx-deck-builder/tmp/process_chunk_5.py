import json

data = [
  {"front": "信じる", "front_phonetic": "しんじる", "back": "Tin tưởng", "tag": "verb", "ex": "私は彼の話を信じる。(Tôi tin câu chuyện của anh ấy.)"},
  {"front": "捨てる", "front_phonetic": "すてる", "back": "Vứt, bỏ", "tag": "verb", "ex": "ここにゴミを捨てないでください。(Xin đừng vứt rác ở đây.)"},
  {"front": "育てる", "front_phonetic": "そだてる", "back": "Nuôi trồng", "tag": "verb", "ex": "花を育てるのが好きです。(Tôi thích trồng hoa.)"},
  {"front": "倒れる", "front_phonetic": "たおれる", "back": "Đổ", "tag": "verb", "ex": "台風で木が倒れた。(Cây bị đổ do bão.)"},
  {"front": "助ける", "front_phonetic": "たすける", "back": "Giúp đỡ", "tag": "verb", "ex": "困っている人を助ける。(Giúp đỡ người đang gặp khó khăn.)"},
  {"front": "建てる", "front_phonetic": "たてる", "back": "Xây dựng", "tag": "verb", "ex": "将来、自分の家を建てたいです。(Tương lai tôi muốn xây nhà của riêng mình.)"},
  {"front": "足りる", "front_phonetic": "たりる", "back": "Đủ", "tag": "verb", "ex": "時間が足りなくて、全部できませんでした。(Vì không đủ thời gian nên tôi không thể làm hết.)"},
  {"front": "捕まえる", "front_phonetic": "つかまえる", "back": "Nắm chặt, giữ chặt", "tag": "verb", "ex": "警察が泥棒を捕まえた。(Cảnh sát đã bắt được kẻ trộm.)"},
  {"front": "伝える", "front_phonetic": "つたえる", "back": "Truyền đạt", "tag": "verb", "ex": "先生に伝えてください。(Xin hãy truyền đạt lại cho giáo viên.)"},
  {"front": "続ける", "front_phonetic": "つづける", "back": "Tiếp tục", "tag": "verb", "ex": "日本語の勉強を続けます。(Tôi sẽ tiếp tục học tiếng Nhật.)"},
  {"front": "務める", "front_phonetic": "つとめる", "back": "Làm việc", "tag": "verb", "ex": "会社で務めています。(Tôi đang làm việc ở công ty.)"},
  {"front": "届ける", "front_phonetic": "とどける", "back": "Chuyển đến", "tag": "verb", "ex": "荷物を家まで届けます。(Tôi sẽ chuyển hành lý đến tận nhà.)"},
  {"front": "慣れる", "front_phonetic": "なれる", "back": "Quen với", "tag": "verb", "ex": "日本の生活に慣れましたか。(Bạn đã quen với cuộc sống ở Nhật chưa?)"},
  {"front": "逃げる", "front_phonetic": "にげる", "back": "Chạy trốn", "tag": "verb", "ex": "泥棒が逃げた。(Kẻ trộm đã chạy thoát.)"},
  {"front": "似る", "front_phonetic": "にる", "back": "Giống", "tag": "verb", "ex": "お母さんに顔がよく似ている。(Khuôn mặt rất giống mẹ.)"},
  {"front": "乗り換える", "front_phonetic": "のりかえる", "back": "Chuyển đổi tàu", "tag": "verb", "ex": "東京駅で新幹線に乗り換えます。(Chuyển sang tàu shinkansen ở ga Tokyo.)"},
  {"front": "晴れる", "front_phonetic": "はれる", "back": "Có nắng, thời tiết đẹp", "tag": "verb", "ex": "明日は晴れるでしょう。(Ngày mai chắc trời sẽ nắng.)"},
  {"front": "褒める", "front_phonetic": "ほめる", "back": "Khen", "tag": "verb", "ex": "先生に褒められました。(Tôi được giáo viên khen.)"},
  {"front": "負ける", "front_phonetic": "まける", "back": "Thua", "tag": "verb", "ex": "試合に負けてしまった。(Tôi đã thua trận đấu mất rồi.)"},
  {"front": "間違える", "front_phonetic": "まちがえる", "back": "Nhầm lẫn", "tag": "verb", "ex": "電話番号を間違えました。(Tôi đã nhầm số điện thoại.)"},
  {"front": "見える", "front_phonetic": "みえる", "back": "Có thể nhìn", "tag": "verb", "ex": "ここから富士山が見えます。(Từ đây có thể nhìn thấy núi Phú Sĩ.)"},
  {"front": "見せる", "front_phonetic": "みせる", "back": "Cho xem", "tag": "verb", "ex": "パスポートを見せてください。(Hãy cho tôi xem hộ chiếu.)"},
  {"front": "見つける", "front_phonetic": "みつける", "back": "Tìm kiếm, tìm thấy", "tag": "verb", "ex": "新しい仕事を見つけた。(Tôi đã tìm được công việc mới.)"},
  {"front": "もてる", "front_phonetic": "", "back": "Thu hút, có duyên đào hoa", "tag": "verb", "ex": "彼は女の子にとてももてる。(Anh ấy rất đào hoa với các cô gái.)"},
  {"front": "痩せる", "front_phonetic": "やせる", "back": "Gầy đi", "tag": "verb", "ex": "病気で少し痩せた。(Tôi đã gầy đi một chút vì bị ốm.)"},
  {"front": "汚れる", "front_phonetic": "よごれる", "back": "Bị bẩn", "tag": "verb", "ex": "服が汚れてしまった。(Quần áo đã bị bẩn mất rồi.)"},
  {"front": "掛ける", "front_phonetic": "（かぎを）かける", "back": "Khóa", "tag": "verb", "ex": "ドアに鍵を掛ける。(Khóa cửa lại.)"},
  {"front": "心配する", "front_phonetic": "しんぱいする", "back": "Lo lắng", "tag": "verb", "ex": "親を心配させないで。(Đừng làm cho bố mẹ lo lắng.)"},
  {"front": "安心する", "front_phonetic": "あんしんする", "back": "Yên tâm", "tag": "verb", "ex": "テストが終わって安心した。(Kỳ thi kết thúc nên tôi đã yên tâm.)"},
  {"front": "驚く", "front_phonetic": "びっくりする おどろく", "back": "Giật mình, ngạc nhiên", "tag": "verb", "ex": "ニュースを聞いて驚いた。(Nghe tin tức xong tôi đã ngạc nhiên.)"},
  {"front": "がっかりする", "front_phonetic": "", "back": "Thất vọng", "tag": "verb", "ex": "試合に負けてがっかりした。(Tôi đã thất vọng vì thua trận đấu.)"},
  {"front": "質問する", "front_phonetic": "しつもんする", "back": "Câu hỏi", "tag": "verb", "ex": "先生に質問します。(Tôi sẽ đặt câu hỏi cho giáo viên.)"},
  {"front": "予約する", "front_phonetic": "よやくする", "back": "Đặt chỗ, đặt trước", "tag": "verb", "ex": "ホテルの部屋を予約する。(Tôi đặt trước phòng khách sạn.)"},
  {"front": "メモする", "front_phonetic": "", "back": "Ghi chép", "tag": "verb", "ex": "大切なことをメモする。(Ghi chép lại những điều quan trọng.)"},
  {"front": "案内する", "front_phonetic": "あんないする", "back": "Hướng dẫn", "tag": "verb", "ex": "町を案内しますよ。(Tôi sẽ hướng dẫn quanh thành phố nhé.)"},
  {"front": "遠慮する", "front_phonetic": "えんりょする", "back": "Ngại ngần, làm khách", "tag": "verb", "ex": "遠慮しないでたくさん食べてください。(Đừng ngại, hãy ăn nhiều vào nhé.)"},
  {"front": "尊敬する", "front_phonetic": "そんけいする", "back": "Tôn kính, nể", "tag": "verb", "ex": "先生を尊敬しています。(Tôi rất tôn kính giáo viên.)"},
  {"front": "挨拶する", "front_phonetic": "あいさつする", "back": "Chào hỏi", "tag": "verb", "ex": "近所の人に挨拶する。(Chào hỏi người hàng xóm.)"},
  {"front": "出席する", "front_phonetic": "しゅっせきする", "back": "Tham gia, tham dự", "tag": "verb", "ex": "明日の会議に出席します。(Ngày mai tôi sẽ tham dự cuộc họp.)"},
  {"front": "相談する", "front_phonetic": "そうだんする", "back": "Trao đổi, bàn bạc", "tag": "verb", "ex": "友達に相談します。(Tôi sẽ bàn bạc với bạn bè.)"},
  {"front": "生産する", "front_phonetic": "せいさんする", "back": "Sinh sản", "tag": "verb", "ex": "この工場では車を生産しています。(Nhà máy này đang sản xuất ô tô.)"},
  {"front": "輸入する", "front_phonetic": "ゆにゅうする", "back": "Nhập khẩu", "tag": "verb", "ex": "日本は米を輸入しています。(Nhật Bản đang nhập khẩu gạo.)"},
  {"front": "輸出する", "front_phonetic": "ゆしゅつする", "back": "Xuất khẩu", "tag": "verb", "ex": "日本の車は世界へ輸出されている。(Ô tô Nhật Bản được xuất khẩu ra thế giới.)"},
  {"front": "計画する", "front_phonetic": "けいかくする", "back": "Kế hoạch", "tag": "verb", "ex": "旅行を計画する。(Lên kế hoạch đi du lịch.)"},
  {"front": "運転する", "front_phonetic": "うんてんする", "back": "Lái xe", "tag": "verb", "ex": "車を運転することができます。(Tôi có thể lái ô tô.)"},
  {"front": "用意する/準備する/支度する", "front_phonetic": "よういする/じゅんびする/したくする", "back": "Chuẩn bị", "tag": "verb", "ex": "パーティーの準備をする。(Chuẩn bị cho bữa tiệc.)"},
  {"front": "競争する", "front_phonetic": "きょうそうする", "back": "Đấu tranh", "tag": "verb", "ex": "友達と競争する。(Cạnh tranh với bạn bè.)"},
  {"front": "入院する", "front_phonetic": "にゅういんする", "back": "Nhập viện", "tag": "verb", "ex": "病気で入院しました。(Tôi đã nhập viện vì bị ốm.)"},
  {"front": "退院する", "front_phonetic": "たいいんする", "back": "Xuất viện", "tag": "verb", "ex": "明日、退院します。(Ngày mai tôi sẽ xuất viện.)"},
  {"front": "説明する", "front_phonetic": "せつめいする", "back": "Thuyết minh, giải thích", "tag": "verb", "ex": "使い方の説明をします。(Tôi sẽ giải thích cách sử dụng.)"},
  {"front": "入学する", "front_phonetic": "にゅうがくする", "back": "Nhập học", "tag": "verb", "ex": "大学に入学する。(Nhập học đại học.)"},
  {"front": "卒業する", "front_phonetic": "そつぎょうする", "back": "Tốt nghiệp", "tag": "verb", "ex": "来年、大学を卒業します。(Năm sau tôi sẽ tốt nghiệp đại học.)"},
  {"front": "確認する", "front_phonetic": "かくにんする", "back": "Xác nhận", "tag": "verb", "ex": "メールを確認してください。(Xin hãy xác nhận email.)"},
  {"front": "連絡する", "front_phonetic": "れんらくする", "back": "Liên lạc", "tag": "verb", "ex": "後で連絡します。(Tôi sẽ liên lạc sau.)"},
  {"front": "研究する", "front_phonetic": "けんきゅうする", "back": "Nghiên cứu", "tag": "verb", "ex": "大学で歴史を研究しています。(Tôi đang nghiên cứu lịch sử ở đại học.)"},
  {"front": "注文する", "front_phonetic": "ちゅうもんする", "back": "Đặt, gọi món", "tag": "verb", "ex": "レストランで料理を注文する。(Gọi món ở nhà hàng.)"},
  {"front": "洗濯する", "front_phonetic": "せんたくする", "back": "Giặt", "tag": "verb", "ex": "毎日、服を洗濯します。(Tôi giặt quần áo mỗi ngày.)"},
  {"front": "合格する", "front_phonetic": "ごうかくする", "back": "Đỗ, đậu ( kỳ thi)", "tag": "verb", "ex": "N4の試験に合格した。(Tôi đã đỗ kỳ thi N4.)"},
  {"front": "感動する", "front_phonetic": "かんどうする", "back": "Cảm động", "tag": "verb", "ex": "映画を見て感動しました。(Tôi đã cảm động khi xem bộ phim.)"},
  {"front": "離婚する", "front_phonetic": "りこんする", "back": "Ly hôn", "tag": "verb", "ex": "両親が離婚した。(Bố mẹ tôi đã ly hôn.)"}
]

out_data = []
for item in data:
    out_item = {
        "front": item["front"],
        "front_phonetic": item["front_phonetic"],
        "back": item["back"],
        "examples": [item["ex"]],
        "tags": ["jlpt-n4", item["tag"]]
    }
    out_data.append(out_item)

with open(r"D:\Dev\NodeJS\alpha-studio\tools\vocabflip\.claude\skills\vocabflip-docx-deck-builder\tmp\chunk_5_out.json", "w", encoding="utf-8") as f:
    json.dump(out_data, f, ensure_ascii=False, indent=2)

print("Done")
