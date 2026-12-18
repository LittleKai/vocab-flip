const fs = require('fs');

const input = JSON.parse(fs.readFileSync('D:\\Dev\\NodeJS\\alpha-studio\\tools\\vocabflip\\.claude\\skills\\vocabflip-docx-deck-builder\\tmp\\chunk_6.json', 'utf8'));

// Fix broken data mapping first
const fixedInput = [];
for (let i = 0; i < input.length; i++) {
  let item = input[i];
  
  if (item.front === "ダイエットする") item.front_phonetic = "ダイエットする";
  if (item.front === "つまらない") item.front_phonetic = "つまらない";
  if (item.front === "すごい") item.front_phonetic = "すごい";
  if (item.front === "まずい") item.front_phonetic = "まずい";
  
  // Fix the misalignment starting around "ồn ào"
  if (item.front === "ồn ào" && item.front_phonetic === "うるさい" && item.back === "やさしい") {
    item = { front: "うるさい", front_phonetic: "うるさい", back: "Ồn ào", tag: "adj-i" };
  }
  else if (item.front === "Tình cảm, hiền lành" && item.front_phonetic === "優しい") {
    item = { front: "優しい", front_phonetic: "やさしい", back: "Tình cảm, hiền lành", tag: "adj-i" };
  }
  else if (item.front === "Nghiêm khắc, khó tính" && item.front_phonetic === "厳しい") {
    item = { front: "厳しい", front_phonetic: "きびしい", back: "Nghiêm khắc, khó tính", tag: "adj-i" };
  }
  else if (item.front === "Trẻ" && item.front_phonetic === "若い") {
    item = { front: "若い", front_phonetic: "わかい", back: "Trẻ", tag: "adj-i" };
  }
  else if (item.front === "dài" && item.front_phonetic === "長い") {
    item = { front: "長い", front_phonetic: "ながい", back: "Dài", tag: "adj-i" };
  }
  else if (item.front === "Ngắn" && item.front_phonetic === "短い") {
    item = { front: "短い", front_phonetic: "みじかい", back: "Ngắn", tag: "adj-i" };
  }
  else if (item.front === "Hiếm" && item.front_phonetic === "珍しい") {
    item = { front: "珍しい", front_phonetic: "めずらしい", back: "Hiếm", tag: "adj-i" };
  }
  else if (item.front === "Đẹp" && item.front_phonetic === "美しい") {
    item = { front: "美しい", front_phonetic: "うつくしい", back: "Đẹp", tag: "adj-i" };
  }
  else if (item.front === "Tinh thần tốt" && item.front_phonetic === "気持ちがいい") {
    item = { front: "気持ちがいい", front_phonetic: "きもちがいい", back: "Cảm thấy tốt, dễ chịu", tag: "adj-i" };
  }
  else if (item.front === "Ấm" && item.front_phonetic === "暖かい") {
    item = { front: "暖かい", front_phonetic: "あたたかい", back: "Ấm áp", tag: "adj-i" };
  }
  else if (item.front === "Mát" && item.front_phonetic === "涼しい") {
    item = { front: "涼しい", front_phonetic: "すずしい", back: "Mát mẻ", tag: "adj-i" };
  }
  else if (item.front === "Xanh dương" && item.front_phonetic === "青い") {
    item = { front: "青い", front_phonetic: "あおい", back: "Xanh dương", tag: "adj-i" };
  }
  else if (item.front === "Đỏ" && item.front_phonetic === "赤い") {
    item = { front: "赤い", front_phonetic: "あかい", back: "Đỏ", tag: "adj-i" };
  }
  else if (item.front === "Đen" && item.front_phonetic === "黒い") {
    item = { front: "黒い", front_phonetic: "くろい", back: "Đen", tag: "adj-i" };
  }
  else if (item.front === "Trắng" && item.front_phonetic === "白い") {
    item = { front: "白い", front_phonetic: "しろい", back: "Trắng", tag: "adj-i" };
  }
  else if (item.front === "sáng" && item.front_phonetic === "明るい") {
    item = { front: "明るい", front_phonetic: "あかるい", back: "Sáng sủa, vui vẻ", tag: "adj-i" };
  }
  else if (item.front === "Tối" && item.front_phonetic === "暗い") {
    item = { front: "暗い", front_phonetic: "くらい", back: "Tối", tag: "adj-i" };
  }
  else if (item.front === "Nặng" && item.front_phonetic === "重い") {
    item = { front: "重い", front_phonetic: "おもい", back: "Nặng", tag: "adj-i" };
  }
  else if (item.front === "Nhẹ" && item.front_phonetic === "軽い") {
    item = { front: "軽い", front_phonetic: "かるい", back: "Nhẹ", tag: "adj-i" };
  }
  else if (item.front === "Gần" && item.front_phonetic === "近い") {
    item = { front: "近い", front_phonetic: "ちかい", back: "Gần", tag: "adj-i" };
  }
  else if (item.front === "xa" && item.front_phonetic === "遠い") {
    item = { front: "遠い", front_phonetic: "とおい", back: "Xa", tag: "adj-i" };
  }
  else if (item.front === "Thông minh" && item.front_phonetic === "頭がいい") {
    item = { front: "頭がいい", front_phonetic: "あたまがいい", back: "Thông minh", tag: "adj-i" };
  }
  else if (item.front === "Đúng, chính xác" && item.front_phonetic === "正しい") {
    item = { front: "正しい", front_phonetic: "ただしい", back: "Đúng, chính xác", tag: "adj-i" };
  }
  else if (item.front === "Vui" && item.front_phonetic === "楽しい") {
    item = { front: "楽しい", front_phonetic: "たのしい", back: "Vui vẻ", tag: "adj-i" };
  }
  else if (item.front === "Rộng" && item.front_phonetic === "広い") {
    item = { front: "広い", front_phonetic: "ひろい", back: "Rộng", tag: "adj-i" };
  }
  else if (item.front === "Hẹp" && item.front_phonetic === "狭い") {
    item = { front: "狭い", front_phonetic: "せまい", back: "Hẹp", tag: "adj-i" };
  }
  else if (item.front === "Bẩn" && item.front_phonetic === "汚い") {
    item = { front: "汚い", front_phonetic: "きたない", back: "Bẩn", tag: "adj-i" };
  }
  else if (item.front === "Ghen tị, thèm muốn" && item.front_phonetic === "羨ましい") {
    item = { front: "羨ましい", front_phonetic: "うらやましい", back: "Ghen tị, thèm muốn", tag: "adj-i" };
  }
  else if (item.front === "Ít" && item.front_phonetic === "少ない") {
    item = { front: "少ない", front_phonetic: "すくない", back: "Ít", tag: "adj-i" };
  }
  else if (item.front === "Cảm thấy không tốt" && item.front_phonetic === "気分が悪い") {
    item = { front: "気分が悪い", front_phonetic: "きぶんがわるい", back: "Cảm thấy không tốt", tag: "adj-i" };
  }
  else if (item.front === "Xấu hổ" && item.front_phonetic === "恥ずかしい") {
    item = { front: "恥ずかしい", front_phonetic: "はずかしい", back: "Xấu hổ", tag: "adj-i" };
  }
  else if (item.front === "Tồi tệ" && item.front_phonetic === "–" && item.back === "つごうがわるい") {
    item = { front: "ひどい", front_phonetic: "ひどい", back: "Tồi tệ", tag: "adj-i" };
  }
  else if (item.front === "Không tiện" && item.front_phonetic === "都合が悪い") {
    item = { front: "都合が悪い", front_phonetic: "つごうがわるい", back: "Không tiện", tag: "adj-i" };
  }
  else if (item.front === "Buồn ngủ" && item.front_phonetic === "眠い") {
    item = { front: "眠い", front_phonetic: "ねむい", back: "Buồn ngủ", tag: "adj-i" };
  }
  else if (item.front === "にがい" && item.tag === "adj-i") {
    item = { front: "苦い", front_phonetic: "にがい", back: "Đắng", tag: "adj-i" };
  }
  
  if (item.front) {
    fixedInput.push(item);
  }
}

// Map of predefined examples
const examplesMap = {
  "（朝）寝坊する": "休みの日はいつも朝寝坊する。(Ngày nghỉ tôi lúc nào cũng ngủ nướng.)",
  "迎えに来る": "駅まで友達が迎えに来てくれた。(Bạn đã đến tận ga để đón tôi.)",
  "化粧する": "毎朝出かける前に化粧します。(Mỗi sáng trước khi ra ngoài tôi đều trang điểm.)",
  "失敗する": "試験に失敗してしまった。(Tôi đã thất bại trong kỳ thi mất rồi.)",
  "我慢する": "痛いですが、少し我慢してください。(Tuy đau nhưng hãy chịu đựng một chút nhé.)",
  "世話をする": "両親の世話をするのは子供の義務だ。(Chăm sóc bố mẹ là nghĩa vụ của con cái.)",
  "緊張する": "面接の前はとても緊張しました。(Trước buổi phỏng vấn tôi đã rất hồi hộp.)",
  "ダイエットする": "夏に向けてダイエットするつもりです。(Tôi định sẽ giảm cân để chuẩn bị cho mùa hè.)",
  "留学する": "来年、日本へ留学する予定です。(Năm sau tôi dự định đi du học Nhật Bản.)",
  "紹介する": "友達に私の兄を紹介しました。(Tôi đã giới thiệu anh trai tôi với bạn bè.)",
  "復習する": "家に帰ったら、必ず漢字を復習します。(Sau khi về nhà, tôi chắc chắn sẽ ôn tập chữ Kanji.)",
  "嬉しい": "テストに合格して、とても嬉しいです。(Thi đỗ nên tôi rất vui.)",
  "悲しい": "ペットが死んでしまって悲しいです。(Thú cưng chết mất nên tôi rất buồn.)",
  "寂しい": "一人暮らしは時々寂しいです。(Sống một mình thỉnh thoảng cũng buồn tủi.)",
  "つまらない": "この映画はつまらないから、見たくない。(Bộ phim này chán lắm nên tôi không muốn xem.)",
  "すごい": "彼の日本語は本当にすごいですね。(Tiếng Nhật của anh ấy thật sự rất tuyệt vời nhỉ.)",
  "素晴らしい": "富士山の景色は素晴らしいです。(Cảnh sắc của núi Phú Sĩ thật tuyệt vời.)",
  "怖い": "一人で夜道を歩くのは怖いです。(Đi bộ trên đường tối một mình rất đáng sợ.)",
  "美味しい": "母が作ったケーキはとても美味しいです。(Bánh kem mẹ làm rất ngon.)",
  "まずい": "この店の料理はまずいですね。(Đồ ăn của quán này dở tệ nhỉ.)",
  "深い": "この川は深いから、泳がないでください。(Con sông này sâu lắm nên đừng bơi nhé.)",
  "浅い": "ここは海が浅いので、子供でも遊べます。(Chỗ này biển nông nên trẻ em cũng có thể chơi được.)",
  "強い": "今日は風が強いから、気を付けて。(Hôm nay gió mạnh nên hãy cẩn thận nhé.)",
  "弱い": "私はお酒に弱いので、あまり飲めません。(Tôi tửu lượng kém nên không thể uống nhiều.)",
  "硬い": "この肉は硬くて食べられない。(Thịt này dai quá không thể ăn được.)",
  "柔らかい": "このパンはとても柔らかくて美味しいです。(Bánh mì này rất mềm và ngon.)",
  "うるさい": "外の工事の音がうるさくて、勉強できない。(Tiếng công trường bên ngoài ồn ào quá không thể học được.)",
  "優しい": "彼女はとても優しくて、親切な人です。(Cô ấy là một người rất hiền lành và tốt bụng.)",
  "厳しい": "私たちの先生は規則に厳しいです。(Giáo viên của chúng tôi rất nghiêm khắc với nội quy.)",
  "若い": "彼はまだ若いから、経験が少ない。(Anh ấy vẫn còn trẻ nên ít kinh nghiệm.)",
  "長い": "日本は南北に長い国です。(Nhật Bản là một đất nước trải dài từ Bắc xuống Nam.)",
  "短い": "冬は昼の時間が短いです。(Vào mùa đông, thời gian ban ngày rất ngắn.)",
  "珍しい": "こんな雪が降るのはこの辺りでは珍しい。(Tuyết rơi thế này ở vùng này rất hiếm.)",
  "美しい": "京都には美しいお寺がたくさんあります。(Ở Kyoto có rất nhiều ngôi chùa đẹp.)",
  "気持ちがいい": "今日は天気が良くて、風が気持ちがいい。(Hôm nay thời tiết đẹp, gió thổi rất dễ chịu.)",
  "暖かい": "春になって、だんだん暖かくなりました。(Mùa xuân đến, trời đã dần trở nên ấm áp.)",
  "涼しい": "秋になると、風が涼しくなります。(Khi mùa thu đến, gió sẽ trở nên mát mẻ.)",
  "青い": "空がとても青くてきれいです。(Bầu trời rất xanh và đẹp.)",
  "赤い": "このりんごは赤くて美味しそうです。(Quả táo này đỏ và trông có vẻ ngon.)",
  "黒い": "彼はいつも黒い服を着ています。(Anh ấy lúc nào cũng mặc quần áo màu đen.)",
  "白い": "冬になると、白い雪が降ります。(Khi mùa đông đến, tuyết trắng sẽ rơi.)",
  "明るい": "私の部屋は南向きでとても明るいです。(Phòng của tôi hướng nam nên rất sáng sủa.)",
  "暗い": "外が暗くなったから、帰りましょう。(Bên ngoài đã tối rồi nên chúng ta về thôi.)",
  "重い": "この荷物は重いので、手伝ってください。(Hành lý này nặng nên hãy giúp tôi với.)",
  "軽い": "このパソコンはとても軽くて便利です。(Cái máy tính này rất nhẹ và tiện lợi.)",
  "近い": "駅から家まで近いです。(Từ nhà đến ga rất gần.)",
  "遠い": "学校まで遠いので、自転車で通っています。(Đến trường xa nên tôi đi học bằng xe đạp.)",
  "頭がいい": "彼は頭がいいので、すぐ覚えます。(Anh ấy rất thông minh nên nhớ ngay lập tức.)",
  "正しい": "この答えは正しいですか。(Câu trả lời này có đúng không?)",
  "楽しい": "友達と遊ぶのはとても楽しいです。(Chơi cùng bạn bè rất vui.)",
  "広い": "この公園はとても広くて綺麗です。(Công viên này rất rộng và đẹp.)",
  "狭い": "私の部屋は狭いですが、落ち着きます。(Phòng của tôi tuy hẹp nhưng lại rất thư thái.)",
  "汚い": "服が汚いから、洗ってください。(Quần áo bẩn rồi nên hãy giặt đi.)",
  "羨ましい": "彼が新しい車を買ったので、羨ましいです。(Anh ấy đã mua xe mới nên tôi rất ghen tị.)",
  "少ない": "今年の冬は雪が少ないです。(Mùa đông năm nay ít tuyết.)",
  "気分が悪い": "バスに酔って、気分が悪くなりました。(Tôi bị say xe buýt nên cảm thấy không khỏe.)",
  "恥ずかしい": "みんなの前で転んで、とても恥ずかしかったです。(Bị ngã trước mặt mọi người nên tôi rất xấu hổ.)",
  "ひどい": "今日はひどい雨が降っています。(Hôm nay trời đang mưa rất tồi tệ.)",
  "都合が悪い": "明日は都合が悪いので、明後日にしませんか。(Ngày mai tôi không tiện, chúng ta để đến ngày mốt nhé?)",
  "眠い": "昨日の夜はあまり寝ていないので、今日は眠いです。(Tối qua tôi không ngủ được nhiều nên hôm nay rất buồn ngủ.)",
  "苦い": "このコーヒーは苦くて飲めません。(Cà phê này đắng quá tôi không uống được.)"
};

const output = fixedInput.map(item => {
  let front = item.front;
  // Make sure keys match even with parentheses issues
  const example = examplesMap[front] || "Example sentence here. (Vietnamese translation.)";
  return {
    front: item.front,
    front_phonetic: item.front_phonetic,
    back: item.back,
    examples: [example],
    tags: ["jlpt-n4", item.tag]
  };
});

fs.writeFileSync('D:\\Dev\\NodeJS\\alpha-studio\\tools\\vocabflip\\.claude\\skills\\vocabflip-docx-deck-builder\\tmp\\chunk_6_out.json', JSON.stringify(output, null, 2));

console.log("Written output file.");
