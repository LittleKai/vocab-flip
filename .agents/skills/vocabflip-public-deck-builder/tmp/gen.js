const fs = require('fs');

const words = [
  // Greetings
  { front: "おはよう", phonetic: "おはよう", back: "chào buổi sáng (int) [ohayou]", ex: "おはようございます。 - Chào buổi sáng." },
  { front: "こんにちは", phonetic: "こんにちは", back: "chào buổi chiều, xin chào (int) [konnichiwa]", ex: "こんにちは、お元気ですか。 - Xin chào, bạn khỏe không?" },
  { front: "こんばんは", phonetic: "こんばんは", back: "chào buổi tối (int) [konbanwa]", ex: "こんばんは。 - Chào buổi tối." },
  { front: "ありがとう", phonetic: "ありがとう", back: "cảm ơn (int) [arigatou]", ex: "どうもありがとう。 - Rất cảm ơn." },
  { front: "さようなら", phonetic: "さようなら", back: "tạm biệt (int) [sayounara]", ex: "先生、さようなら。 - Tạm biệt thầy/cô." },
  { front: "すみません", phonetic: "すみません", back: "xin lỗi, làm phiền (int) [sumimasen]", ex: "すみません、トイレはどこですか。 - Xin lỗi, nhà vệ sinh ở đâu?" },
  { front: "はい", phonetic: "はい", back: "vâng, dạ (int) [hai]", ex: "はい、そうです。 - Vâng, đúng vậy." },
  { front: "いいえ", phonetic: "いいえ", back: "không (int) [iie]", ex: "いいえ、違います。 - Không, sai rồi." },

  // Family
  { front: "家族", phonetic: "かぞく", back: "gia đình [kazoku] (n)", ex: "私の家族は4人です。 - Gia đình tôi có 4 người." },
  { front: "父", phonetic: "ちち", back: "bố (của mình) [chichi] (n)", ex: "父は会社員です。 - Bố tôi là nhân viên công ty." },
  { front: "母", phonetic: "はは", back: "mẹ (của mình) [haha] (n)", ex: "母は料理が上手です。 - Mẹ tôi nấu ăn rất giỏi." },
  { front: "兄", phonetic: "あに", back: "anh trai (của mình) [ani] (n)", ex: "兄は東京にいます。 - Anh trai tôi đang ở Tokyo." },
  { front: "姉", phonetic: "あね", back: "chị gái (của mình) [ane] (n)", ex: "姉は大学生です。 - Chị gái tôi là sinh viên đại học." },
  { front: "弟", phonetic: "おとうと", back: "em trai (của mình) [otouto] (n)", ex: "弟は犬が好きです。 - Em trai tôi thích chó." },
  { front: "妹", phonetic: "いもうと", back: "em gái (của mình) [imouto] (n)", ex: "妹は8歳です。 - Em gái tôi 8 tuổi." },
  { front: "お父さん", phonetic: "おとうさん", back: "bố (của người khác) [otousan] (n)", ex: "お父さんはお元気ですか。 - Bố bạn có khỏe không?" },
  { front: "お母さん", phonetic: "おかあさん", back: "mẹ (của người khác) [okaasan] (n)", ex: "お母さんは先生です。 - Mẹ của bạn ấy là giáo viên." },

  // Food & Drink
  { front: "食べる", phonetic: "たべる", back: "ăn [taberu] (v)", ex: "私はパンを食べます。 - Tôi ăn bánh mì." },
  { front: "飲む", phonetic: "のむ", back: "uống [nomu] (v)", ex: "水を飲みます。 - Tôi uống nước." },
  { front: "水", phonetic: "みず", back: "nước [mizu] (n)", ex: "冷たい水をください。 - Cho tôi nước lạnh." },
  { front: "お茶", phonetic: "おちゃ", back: "trà [ocha] (n)", ex: "お茶を飲みますか。 - Bạn uống trà không?" },
  { front: "ご飯", phonetic: "ごはん", back: "cơm, bữa ăn [gohan] (n)", ex: "朝ご飯を食べました。 - Tôi đã ăn sáng." },
  { front: "パン", phonetic: "ぱん", back: "bánh mì [pan] (n)", ex: "パン屋でパンを買います。 - Tôi mua bánh mì ở tiệm bánh." },
  { front: "肉", phonetic: "にく", back: "thịt [niku] (n)", ex: "肉が好きです。 - Tôi thích thịt." },
  { front: "魚", phonetic: "さかな", back: "cá [sakana] (n)", ex: "魚はおいしいです。 - Cá thì ngon." },
  { front: "卵", phonetic: "たまご", back: "trứng [tamago] (n)", ex: "卵を2つ買いました。 - Tôi đã mua 2 quả trứng." },
  { front: "野菜", phonetic: "やさい", back: "rau [yasai] (n)", ex: "野菜をたくさん食べます。 - Tôi ăn nhiều rau." },
  { front: "果物", phonetic: "くだもの", back: "trái cây [kudamono] (n)", ex: "好きな果物は何ですか。 - Trái cây bạn thích là gì?" },
  { front: "おいしい", phonetic: "おいしい", back: "ngon [oishii] (adj)", ex: "このケーキはとてもおいしいです。 - Cái bánh này rất ngon." },
  { front: "まずい", phonetic: "まずい", back: "dở, không ngon [mazui] (adj)", ex: "この料理はまずいです。 - Món ăn này dở." },

  // Time
  { front: "今", phonetic: "いま", back: "bây giờ [ima] (n)", ex: "今は何時ですか。 - Bây giờ là mấy giờ?" },
  { front: "朝", phonetic: "あさ", back: "buổi sáng [asa] (n)", ex: "朝、6時に起きます。 - Buổi sáng tôi thức dậy lúc 6 giờ." },
  { front: "昼", phonetic: "ひる", back: "buổi trưa [hiru] (n)", ex: "昼ご飯を食べます。 - Tôi ăn bữa trưa." },
  { front: "夜", phonetic: "よる", back: "buổi tối, đêm [yoru] (n)", ex: "夜は勉強します。 - Buổi tối tôi học bài." },
  { front: "今日", phonetic: "きょう", back: "hôm nay [kyou] (n)", ex: "今日はいい天気です。 - Hôm nay thời tiết đẹp." },
  { front: "明日", phonetic: "あした", back: "ngày mai [ashita] (n)", ex: "明日は休みです。 - Ngày mai là ngày nghỉ." },
  { front: "昨日", phonetic: "きのう", back: "hôm qua [kinou] (n)", ex: "昨日は雨でした。 - Hôm qua trời mưa." },
  { front: "今週", phonetic: "こんしゅう", back: "tuần này [konshuu] (n)", ex: "今週は忙しいです。 - Tuần này tôi bận." },
  { front: "来週", phonetic: "らいしゅう", back: "tuần sau [raishuu] (n)", ex: "来週、日本へ行きます。 - Tuần sau tôi đi Nhật." },
  { front: "先週", phonetic: "せんしゅう", back: "tuần trước [senshuu] (n)", ex: "先週、本を買いました。 - Tuần trước tôi đã mua sách." },
  { front: "時計", phonetic: "とけい", back: "đồng hồ [tokei] (n)", ex: "新しい時計を買いました。 - Tôi đã mua một chiếc đồng hồ mới." },
  { front: "時間", phonetic: "じかん", back: "thời gian [jikan] (n)", ex: "時間がありません。 - Không có thời gian." },

  // Places
  { front: "学校", phonetic: "がっこう", back: "trường học [gakkou] (n)", ex: "学校は8時に始まります。 - Trường học bắt đầu lúc 8 giờ." },
  { front: "会社", phonetic: "かいしゃ", back: "công ty [kaisha] (n)", ex: "会社までバスで行きます。 - Tôi đi xe buýt đến công ty." },
  { front: "家", phonetic: "いえ", back: "nhà [ie] (n)", ex: "家で映画を見ます。 - Tôi xem phim ở nhà." },
  { front: "部屋", phonetic: "へや", back: "căn phòng [heya] (n)", ex: "私の部屋は狭いです。 - Phòng của tôi hẹp." },
  { front: "トイレ", phonetic: "といれ", back: "nhà vệ sinh [toire] (n)", ex: "トイレに行ってもいいですか。 - Tôi đi vệ sinh được không?" },
  { front: "お風呂", phonetic: "おふろ", back: "bồn tắm, việc tắm bồn [ofuro] (n)", ex: "お風呂に入ります。 - Tôi đi tắm (bồn)." },
  { front: "銀行", phonetic: "ぎんこう", back: "ngân hàng [ginkou] (n)", ex: "銀行はお休みです。 - Ngân hàng nghỉ làm việc." },
  { front: "郵便局", phonetic: "ゆうびんきょく", back: "bưu điện [yuubinkyoku] (n)", ex: "郵便局で切手を買います。 - Tôi mua tem ở bưu điện." },
  { front: "病院", phonetic: "びょういん", back: "bệnh viện [byouin] (n)", ex: "病院に行きます。 - Tôi đi bệnh viện." },
  { front: "駅", phonetic: "えき", back: "nhà ga [eki] (n)", ex: "駅で友達に会います。 - Tôi gặp bạn ở ga." },

  // Verbs
  { front: "行く", phonetic: "いく", back: "đi [iku] (v)", ex: "明日、デパートへ行きます。 - Ngày mai tôi đi đến trung tâm thương mại." },
  { front: "来る", phonetic: "くる", back: "đến [kuru] (v)", ex: "彼は日本から来ました。 - Anh ấy đến từ Nhật Bản." },
  { front: "帰る", phonetic: "かえる", back: "trở về [kaeru] (v)", ex: "早く家に帰りたいです。 - Tôi muốn về nhà sớm." },
  { front: "見る", phonetic: "みる", back: "nhìn, xem [miru] (v)", ex: "テレビを見ます。 - Tôi xem ti vi." },
  { front: "聞く", phonetic: "きく", back: "nghe, hỏi [kiku] (v)", ex: "音楽を聞きます。 - Tôi nghe nhạc." },
  { front: "読む", phonetic: "よむ", back: "đọc [yomu] (v)", ex: "本を読みます。 - Tôi đọc sách." },
  { front: "書く", phonetic: "かく", back: "viết [kaku] (v)", ex: "手紙を書きます。 - Tôi viết thư." },
  { front: "話す", phonetic: "はなす", back: "nói chuyện [hanasu] (v)", ex: "日本語を話します。 - Tôi nói tiếng Nhật." },
  { front: "買う", phonetic: "かう", back: "mua [kau] (v)", ex: "新しい靴を買いました。 - Tôi đã mua giày mới." },
  { front: "起きる", phonetic: "おきる", back: "thức dậy [okiru] (v)", ex: "毎朝7時に起きます。 - Mỗi sáng tôi thức dậy lúc 7 giờ." },
  { front: "寝る", phonetic: "ねる", back: "ngủ [neru] (v)", ex: "11時に寝ます。 - Tôi ngủ lúc 11 giờ." },
  { front: "働く", phonetic: "はたらく", back: "làm việc [hataraku] (v)", ex: "月曜日から金曜日まで働きます。 - Tôi làm việc từ thứ hai đến thứ sáu." },
  { front: "休む", phonetic: "やすむ", back: "nghỉ ngơi [yasumu] (v)", ex: "今日は少し休みましょう。 - Hôm nay hãy nghỉ ngơi một chút." },
  { front: "勉強する", phonetic: "べんきょうする", back: "học tập [benkyousuru] (v)", ex: "毎日、日本語を勉強します。 - Mỗi ngày tôi đều học tiếng Nhật." },

  // Adjectives
  { front: "大きい", phonetic: "おおきい", back: "to lớn [ookii] (adj)", ex: "大きいりんごを買いました。 - Tôi đã mua quả táo lớn." },
  { front: "小さい", phonetic: "ちいさい", back: "nhỏ bé [chiisai] (adj)", ex: "私の犬は小さいです。 - Con chó của tôi thì nhỏ." },
  { front: "新しい", phonetic: "あたらしい", back: "mới [atarashii] (adj)", ex: "新しい車が欲しいです。 - Tôi muốn có xe hơi mới." },
  { front: "古い", phonetic: "ふるい", back: "cũ [furui] (adj)", ex: "この建物は古いです。 - Tòa nhà này cũ rồi." },
  { front: "良い", phonetic: "よい", back: "tốt [yoi/ii] (adj)", ex: "今日はいい天気ですね。 - Hôm nay thời tiết tốt nhỉ." },
  { front: "悪い", phonetic: "わるい", back: "xấu, tồi [warui] (adj)", ex: "気分が悪いです。 - Cảm thấy trong người không khỏe." },
  { front: "暑い", phonetic: "あつい", back: "nóng [atsui] (adj)", ex: "日本の夏は暑いです。 - Mùa hè ở Nhật rất nóng." },
  { front: "寒い", phonetic: "さむい", back: "lạnh [samui] (adj)", ex: "今日はとても寒いです。 - Hôm nay rất lạnh." },
  { front: "高い", phonetic: "たかい", back: "cao, đắt [takai] (adj)", ex: "このパソコンは高いです。 - Máy tính này đắt." },
  { front: "安い", phonetic: "やすい", back: "rẻ [yasui] (adj)", ex: "このスーパーは安いです。 - Siêu thị này rẻ." },
  { front: "忙しい", phonetic: "いそがしい", back: "bận rộn [isogashii] (adj)", ex: "仕事が忙しいです。 - Công việc bận rộn." },
  { front: "面白い", phonetic: "おもしろい", back: "thú vị [omoshiroi] (adj)", ex: "この映画は面白いです。 - Bộ phim này rất thú vị." },
  { front: "楽しい", phonetic: "たのしい", back: "vui vẻ [tanoshii] (adj)", ex: "パーティーは楽しかったです。 - Bữa tiệc đã rất vui." },
  { front: "難しい", phonetic: "むずかしい", back: "khó [muzukashii] (adj)", ex: "漢字は難しいです。 - Kanji rất khó." },
  { front: "易しい", phonetic: "やさしい", back: "dễ dàng [yasashii] (adj)", ex: "このテストは易しいです。 - Bài kiểm tra này dễ." }
];

const deck = {
  language_code: "ja",
  base_language: "vi",
  category: "jlpt_n5",
  tags: ["jlpt", "n5", "daily", "japanese"],
  title: "Từ vựng JLPT N5 - Đời sống hàng ngày",
  description: "Bộ từ vựng tiếng Nhật cơ bản trình độ JLPT N5 về chủ đề giao tiếp hàng ngày, ăn uống và sinh hoạt.",
  front_fields: ["word", "phonetic"],
  back_fields: ["meaning", "example"],
  image_display_mode: "none",
  image_path: null,
  cards: words.map(w => ({
    front: w.front,
    front_phonetic: w.phonetic,
    back: w.back,
    examples: w.ex
  }))
};

fs.writeFileSync('D:/Dev/NodeJS/alpha-studio/tools/vocabflip/.claude/skills/vocabflip-public-deck-builder/tmp/jlpt_n5_daily.json', JSON.stringify(deck, null, 2));
console.log("JSON generated successfully!");
