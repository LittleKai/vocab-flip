import json

data = [
  {
    "front": "苦い",
    "front_phonetic": "にがい",
    "back": "Đắng",
    "examples": ["この薬はとても苦いです。(Thuốc này rất đắng.)"],
    "tags": ["jlpt-n4", "adj-i"]
  },
  {
    "front": "可愛い",
    "front_phonetic": "かわいい",
    "back": "Dễ thương",
    "examples": ["その猫はとても可愛いですね。(Con mèo đó dễ thương quá nhỉ.)"],
    "tags": ["jlpt-n4", "adj-i"]
  },
  {
    "front": "静かな",
    "front_phonetic": "しずかな",
    "back": "Yên tĩnh",
    "examples": ["ここは静かな町です。(Đây là một thị trấn yên tĩnh.)"],
    "tags": ["jlpt-n4", "adj-na"]
  },
  {
    "front": "賑やかな",
    "front_phonetic": "にぎやかな",
    "back": "Náo nhiệt",
    "examples": ["週末はいつも賑やかな通りです。(Cuối tuần con phố này lúc nào cũng náo nhiệt.)"],
    "tags": ["jlpt-n4", "adj-na"]
  },
  {
    "front": "安全な",
    "front_phonetic": "あんぜんな",
    "back": "An toàn",
    "examples": ["ここは夜でも安全な場所です。(Đây là một nơi an toàn ngay cả vào ban đêm.)"],
    "tags": ["jlpt-n4", "adj-na"]
  },
  {
    "front": "危険な",
    "front_phonetic": "きけんな",
    "back": "Nguy hiểm",
    "examples": ["その川で泳ぐのは危険です。(Bơi ở con sông đó rất nguy hiểm.)"],
    "tags": ["jlpt-n4", "adj-na"]
  },
  {
    "front": "真面目な",
    "front_phonetic": "まじめな",
    "back": "Nghiêm túc, chăm chỉ",
    "examples": ["彼は真面目な学生です。(Anh ấy là một học sinh chăm chỉ.)"],
    "tags": ["jlpt-n4", "adj-na"]
  },
  {
    "front": "必要な",
    "front_phonetic": "ひつような",
    "back": "Cần thiết",
    "examples": ["仕事に必要なパソコンを買いました。(Tôi đã mua chiếc máy tính cần thiết cho công việc.)"],
    "tags": ["jlpt-n4", "adj-na"]
  },
  {
    "front": "嫌な",
    "front_phonetic": "いやな",
    "back": "Không thích, khó chịu",
    "examples": ["今日は嫌な天気ですね。(Hôm nay thời tiết thật khó chịu nhỉ.)"],
    "tags": ["jlpt-n4", "adj-na"]
  },
  {
    "front": "残念な",
    "front_phonetic": "ざんねんな",
    "back": "Đáng tiếc",
    "examples": ["パーティーに行けなくて残念です。(Thật đáng tiếc vì tôi không thể đến bữa tiệc.)"],
    "tags": ["jlpt-n4", "adj-na"]
  },
  {
    "front": "親切な",
    "front_phonetic": "しんせつな",
    "back": "Thân thiện",
    "examples": ["彼女はとても親切な人です。(Cô ấy là một người rất thân thiện.)"],
    "tags": ["jlpt-n4", "adj-na"]
  },
  {
    "front": "変な",
    "front_phonetic": "へんな",
    "back": "Kỳ lạ",
    "examples": ["外で変な音がしました。(Có một âm thanh kỳ lạ ở bên ngoài.)"],
    "tags": ["jlpt-n4", "adj-na"]
  },
  {
    "front": "便利な",
    "front_phonetic": "べんりな",
    "back": "Tiện lợi",
    "examples": ["この道具はとても便利です。(Dụng cụ này rất tiện lợi.)"],
    "tags": ["jlpt-n4", "adj-na"]
  },
  {
    "front": "不便な",
    "front_phonetic": "ふべんな",
    "back": "Bất tiện",
    "examples": ["田舎の生活は少し不便です。(Cuộc sống ở vùng quê có chút bất tiện.)"],
    "tags": ["jlpt-n4", "adj-na"]
  },
  {
    "front": "特別な",
    "front_phonetic": "とくべつな",
    "back": "Đặc biệt",
    "examples": ["今日は私にとって特別な日です。(Hôm nay là một ngày đặc biệt đối với tôi.)"],
    "tags": ["jlpt-n4", "adj-na"]
  },
  {
    "front": "有名な",
    "front_phonetic": "ゆうめいな",
    "back": "Nổi tiếng",
    "examples": ["ここは桜が有名な公園です。(Đây là công viên nổi tiếng về hoa anh đào.)"],
    "tags": ["jlpt-n4", "adj-na"]
  },
  {
    "front": "色々な",
    "front_phonetic": "いろいろな",
    "back": "Nhiều, đa dạng",
    "examples": ["スーパーで色々な野菜を買いました。(Tôi đã mua nhiều loại rau ở siêu thị.)"],
    "tags": ["jlpt-n4", "adj-na"]
  },
  {
    "front": "幸せな",
    "front_phonetic": "しあわせな",
    "back": "Hạnh phúc",
    "examples": ["家族と一緒にいる時が一番幸せです。(Lúc ở cùng gia đình là lúc tôi hạnh phúc nhất.)"],
    "tags": ["jlpt-n4", "adj-na"]
  },
  {
    "front": "駄目な",
    "front_phonetic": "だめな",
    "back": "Không được",
    "examples": ["ここに自転車を止めては駄目です。(Không được đỗ xe đạp ở đây.)"],
    "tags": ["jlpt-n4", "adj-na"]
  },
  {
    "front": "けちな",
    "front_phonetic": "けちな",
    "back": "Kẹt sỉ",
    "examples": ["彼は少しけちなところがあります。(Anh ấy có chút kẹt sỉ.)"],
    "tags": ["jlpt-n4", "adj-na"]
  },
  {
    "front": "大切な",
    "front_phonetic": "たいせつな",
    "back": "Quan trọng, quý giá",
    "examples": ["これは私の一番大切な本です。(Đây là cuốn sách quý giá nhất của tôi.)"],
    "tags": ["jlpt-n4", "adj-na"]
  },
  {
    "front": "めちゃくちゃな",
    "front_phonetic": "めちゃくちゃな",
    "back": "Lộn xộn, bừa bãi, cực kỳ",
    "examples": ["部屋がめちゃくちゃですね。(Căn phòng lộn xộn quá nhỉ.)"],
    "tags": ["jlpt-n4", "adj-na"]
  },
  {
    "front": "心配な",
    "front_phonetic": "しんぱいな",
    "back": "Lo lắng",
    "examples": ["明日のテストが少し心配です。(Tôi hơi lo lắng về bài kiểm tra ngày mai.)"],
    "tags": ["jlpt-n4", "adj-na"]
  },
  {
    "front": "貧乏な",
    "front_phonetic": "びんぼうな",
    "back": "Nghèo nàn",
    "examples": ["昔、私の家族はとても貧乏でした。(Ngày xưa, gia đình tôi rất nghèo.)"],
    "tags": ["jlpt-n4", "adj-na"]
  },
  {
    "front": "楽な",
    "front_phonetic": "らくな",
    "back": "Đơn giản, nhàn",
    "examples": ["楽な仕事を探しています。(Tôi đang tìm một công việc nhàn hạ.)"],
    "tags": ["jlpt-n4", "adj-na"]
  },
  {
    "front": "意地悪な",
    "front_phonetic": "いじわるな",
    "back": "Trêu đùa, bắt nạt, tâm địa xấu xa",
    "examples": ["彼は時々意地悪なことを言います。(Anh ấy thỉnh thoảng nói những lời xấu xa.)"],
    "tags": ["jlpt-n4", "adj-na"]
  },
  {
    "front": "無理な",
    "front_phonetic": "むりな",
    "back": "Không thể, quá sức",
    "examples": ["一日でこの本を読むのは無理です。(Việc đọc xong cuốn sách này trong một ngày là không thể.)"],
    "tags": ["jlpt-n4", "adj-na"]
  },
  {
    "front": "無駄な",
    "front_phonetic": "むだな",
    "back": "Lãng phí, vô ích",
    "examples": ["無駄な買い物をしないようにしています。(Tôi cố gắng không mua sắm lãng phí.)"],
    "tags": ["jlpt-n4", "adj-na"]
  },
  {
    "front": "熱心な",
    "front_phonetic": "ねっしんな",
    "back": "Nhiệt tình",
    "examples": ["彼女は仕事にとても熱心です。(Cô ấy rất nhiệt tình với công việc.)"],
    "tags": ["jlpt-n4", "adj-na"]
  },
  {
    "front": "十分な",
    "front_phonetic": "じゅうぶんな",
    "back": "Đủ",
    "examples": ["十分な時間があるので、急がなくてもいいです。(Vì có đủ thời gian nên không cần phải vội.)"],
    "tags": ["jlpt-n4", "adj-na"]
  },
  {
    "front": "複雑な",
    "front_phonetic": "ふくざつな",
    "back": "Phức tạp",
    "examples": ["この機械の使い方は少し複雑です。(Cách sử dụng máy này hơi phức tạp.)"],
    "tags": ["jlpt-n4", "adj-na"]
  },
  {
    "front": "丁寧な",
    "front_phonetic": "ていねいな",
    "back": "Lịch sự, cẩn thận",
    "examples": ["彼はいつも丁寧な言葉を使います。(Anh ấy luôn sử dụng ngôn từ lịch sự.)"],
    "tags": ["jlpt-n4", "adj-na"]
  },
  {
    "front": "失礼な",
    "front_phonetic": "しつれいな",
    "back": "Thất lễ",
    "examples": ["人の話を聞かないのは失礼です。(Việc không lắng nghe người khác nói là thất lễ.)"],
    "tags": ["jlpt-n4", "adj-na"]
  },
  {
    "front": "きっと",
    "front_phonetic": "きっと",
    "back": "Chắc chắn",
    "examples": ["明日はきっと晴れるでしょう。(Ngày mai chắc chắn trời sẽ nắng.)"],
    "tags": ["jlpt-n4", "adv"]
  },
  {
    "front": "やっと",
    "front_phonetic": "やっと",
    "back": "Cuối cùng thì…",
    "examples": ["やっと宿題が終わりました。(Cuối cùng thì cũng làm xong bài tập.)"],
    "tags": ["jlpt-n4", "adv"]
  },
  {
    "front": "さっき",
    "front_phonetic": "さっき",
    "back": "Vừa rồi, lúc nãy",
    "examples": ["さっき田中さんに会いました。(Tôi vừa mới gặp anh Tanaka lúc nãy.)"],
    "tags": ["jlpt-n4", "adv"]
  },
  {
    "front": "もうすぐ",
    "front_phonetic": "もうすぐ",
    "back": "Sắp",
    "examples": ["もうすぐ夏休みが始まります。(Kỳ nghỉ hè sắp bắt đầu rồi.)"],
    "tags": ["jlpt-n4", "adv"]
  },
  {
    "front": "必ず",
    "front_phonetic": "かならず",
    "back": "Nhất định",
    "examples": ["明日は必ず来てください。(Ngày mai nhất định hãy đến nhé.)"],
    "tags": ["jlpt-n4", "adv"]
  },
  {
    "front": "たいてい",
    "front_phonetic": "たいてい",
    "back": "Thông thường",
    "examples": ["日曜日はたいてい家にいます。(Chủ nhật tôi thường ở nhà.)"],
    "tags": ["jlpt-n4", "adv"]
  },
  {
    "front": "ほとんど",
    "front_phonetic": "ほとんど",
    "back": "Hầu hết",
    "examples": ["宿題はほとんど終わりました。(Bài tập hầu như đã làm xong.)"],
    "tags": ["jlpt-n4", "adv"]
  }
]

with open(r'D:\Dev\NodeJS\alpha-studio\tools\vocabflip\.claude\skills\vocabflip-docx-deck-builder\tmp\chunk_7_out.json', 'w', encoding='utf-8') as f:
    json.dump(data, f, ensure_ascii=False, indent=2)
print("Done")
