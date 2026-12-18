import json
import datetime

words = [
    ("どきどき", "どきどき", "hồi hộp, tim đập thình thịch (lo lắng, phấn khích)", "面接の前で胸がどきどきしている。"),
    ("わくわく", "わくわく", "háo hức, mong đợi (vui mừng)", "明日の旅行を考えるとわくわくする。"),
    ("いらいら", "いらいら", "sốt ruột, bực bội (khi mọi thứ không như ý)", "バスが来なくていらいらする。"),
    ("ほっと", "ほっと", "thở phào nhẹ nhõm", "無事にテストが終わってほっとした。"),
    ("すっきり", "すっきり", "sảng khoái, tỉnh táo (sau khi tắm, dọn dẹp)", "シャワーを浴びてすっきりした。"),
    ("がっかり", "がっかり", "thất vọng", "試合に負けてがっかりした。"),
    ("はらはら", "はらはら", "thót tim, lo lắng (sợ điều gì xấu xảy ra)", "映画のアクションシーンではらはらした。"),
    ("そわそわ", "そわそわ", "đứng ngồi không yên, bồn chồn", "テストの結果が気になってそわそわする。"),
    ("もじもじ", "もじもじ", "ngượng ngùng, rụt rè", "彼は恥ずかしそうにもじもじしている。"),
    ("ぼんやり", "ぼんやり", "lơ đãng, mờ nhạt (không tập trung)", "授業中、ぼんやりと窓の外を見ていた。"),
    ("にこにこ", "にこにこ", "cười mỉm, vui vẻ", "彼女はいつもにこにこしている。"),
    ("じろじろ", "じろじろ", "nhìn chằm chằm", "人の顔をじろじろ見るのは失礼だ。"),
    ("ちらちら", "ちらちら", "liếc nhìn, lấp lánh (nhìn trộm hoặc tuyết/đèn nhấp nháy)", "時計をちらちら見る。"),
    ("ぺこぺこ", "ぺこぺこ", "đói meo, đói cồn cào", "朝から何も食べていないので、お腹がぺこぺこだ。"),
    ("からから", "からから", "khát khô, khô khốc", "喉がからからだ。"),
    ("ぱんぱん", "ぱんぱん", "no căng, chật ních", "食べ過ぎてお腹がぱんぱんだ。"),
    ("ぐっすり", "ぐっすり", "ngủ say, ngủ ngon", "昨日は疲れていたので、ぐっすり眠った。"),
    ("うとうと", "うとうと", "ngủ gật, mơ màng", "テレビを見ながらうとうとしてしまった。"),
    ("ペラペラ", "ぺらぺら", "lưu loát, trôi chảy (nói ngoại ngữ)", "彼女は英語がペラペラだ。"),
    ("すらすら", "すらすら", "trôi chảy, trơn tru (đọc, viết)", "難しい漢字をすらすらと書く。"),
    ("ぶつぶつ", "ぶつぶつ", "lầm bầm, càu nhàu", "彼は一人で何かぶつぶつ言っている。"),
    ("どんどん", "どんどん", "nhanh chóng, dồn dập (sự việc tiến triển nhanh)", "雪がどんどん降ってきた。"),
    ("ますます", "ますます", "ngày càng (hơn nữa)", "雨はますます強くなった。"),
    ("ギリギリ", "ぎりぎり", "sát nút, vừa kịp", "電車にギリギリ間に合った。"),
    ("ばっちり", "ばっちり", "hoàn hảo, chuẩn xác", "明日の準備はばっちりだ。"),
    ("ぴったり", "ぴったり", "vừa vặn, chính xác", "この靴は私の足にぴったりだ。"),
    ("うろうろ", "うろうろ", "lảng vảng, đi tha thẩn (không có mục đích rõ)", "道に迷ってうろうろした。"),
    ("ぶらぶら", "ぶらぶら", "đi dạo thong thả, đi dạo vẩn vơ", "休日は町をぶらぶらして過ごす。"),
    ("ふらふら", "ふらふら", "lảo đảo, choáng váng", "熱があって頭がふらふらする。"),
    ("ぐずぐず", "ぐずぐず", "lề mề, chần chừ", "ぐずぐずしていると遅れるよ。"),
    ("ごろごろ", "ごろごろ", "lăn lóc, ầm ầm (ở nhà không làm gì, sấm sét)", "休みの日は家でごろごろしている。"),
    ("のんびり", "のんびり", "thong thả, thong dong", "温泉に入ってのんびりしたい。"),
    ("ゆったり", "ゆったり", "thoải mái, rộng rãi", "ゆったりした服を着る。"),
    ("きらきら", "きらきら", "lấp lánh", "星がきらきら光っている。"),
    ("ぴかぴか", "ぴかぴか", "sáng bóng", "靴をぴかぴかに磨く。"),
    ("ふわふわ", "ふわふわ", "mềm mại, xốp", "このパンはふわふわして美味しい。"),
    ("もちもち", "もちもち", "dẻo, mềm mịn (như bánh mochi)", "このうどんはもちもちしている。"),
    ("さくさく", "さくさく", "giòn tan, nhanh chóng (bánh kẹo, công việc trôi chảy)", "クッキーがさくさくする。"),
    ("カリカリ", "かりかり", "giòn rụm (chiên, nướng)", "ベーコンをカリカリに焼く。"),
    ("つるつる", "つるつる", "trơn tuột, nhẵn nhụi", "氷の上はつるつる滑る。"),
    ("ざらざら", "ざらざら", "thô ráp, sần sùi", "壁がざらざらしている。"),
    ("ぬるぬる", "ぬるぬる", "nhớt nháp, trơn trượt", "魚の表面がぬるぬるしている。"),
    ("べたべた", "べたべた", "dính dính, bám dính", "汗でシャツがべたべたする。"),
    ("めちゃくちゃ", "めちゃくちゃ", "lộn xộn, cực kỳ (tình trạng hỗn loạn)", "部屋の中がめちゃくちゃだ。"),
    ("ごちゃごちゃ", "ごちゃごちゃ", "bừa bộn, lộn xộn", "机の上がごちゃごちゃしている。"),
    ("ばらばら", "ばらばら", "rời rạc, phân tán", "みんなの意見がばらばらだ。"),
    ("ぽろぽろ", "ぽろぽろ", "thánh thót, từng giọt (rơi nước mắt)", "涙がぽろぽろとこぼれた。"),
    ("めろめろ", "めろめろ", "say đắm, mê mẩn", "彼は新しい恋人にめろめろだ。"),
    ("よれよれ", "よれよれ", "nhăn nheo, sờn cũ (quần áo)", "このTシャツはもうよれよれだ。"),
    ("ざーざー", "ざーざー", "rào rào (mưa rơi)", "雨がざーざー降っている。"),
    ("しとしと", "しとしと", "lất phất, nhè nhẹ (mưa)", "雨がしとしとと降る。"),
    ("ちくちく", "ちくちく", "châm chích, nhói (đau, ngứa)", "セーターがちくちくする。"),
    ("ずきずき", "ずきずき", "đau nhức, nhức nhối (đau đầu, răng)", "虫歯がずきずき痛む。"),
    ("ぽかぽか", "ぽかぽか", "ấm áp (thời tiết, cơ thể)", "太陽が出てぽかぽかしてきた。"),
    ("ぞくぞく", "ぞくぞく", "ớn lạnh, rùng mình (sốt, sợ hãi)", "風邪を引いたのか、ぞくぞくする。"),
    ("ばんばん", "ばんばん", "liên tục, dồn dập", "質問をばんばん答える。"),
    ("しんみり", "しんみり", "trầm lắng, tĩnh lặng (cảm giác buồn bã, lắng đọng)", "映画を見てしんみりした気持ちになった。"),
    ("こっそり", "こっそり", "lén lút, vụng trộm", "親に隠れてこっそりゲームをする。"),
    ("どっと", "どっと", "đột nhiên, ào ạt", "仕事が終わってどっと疲れが出た。"),
    ("ぎらぎら", "ぎらぎら", "chói chang, gay gắt (mặt trời)", "夏の太陽がぎらぎらと照りつける。")
]

deck = {
    "name": "Từ Lấy Tiếng Nhật Giao Tiếp - Onomatopoeia",
    "description": "Giải mã 60 từ tượng thanh và tượng hình thú vị nhất thường xuyên xuất hiện trong giao tiếp hàng ngày của người Nhật.",
    "category": "daily",
    "source_language": "ja",
    "target_language": "vi",
    "tags": ["daily", "slang", "onomatopoeia", "conversational"],
    "image_path": "",
    "front_fields": ["word", "phonetic"],
    "back_fields": ["meaning", "example"],
    "cards": []
}

for w, p, m, e in words:
    deck["cards"].append({
        "front": w,
        "front_phonetic": p,
        "back": m,
        "examples": [e]
    })

wrapper = {
    "version": "1.0",
    "exported_at": datetime.datetime.now(datetime.timezone.utc).isoformat().replace('+00:00', 'Z'),
    "decks": [deck]
}

with open(r"D:\Dev\NodeJS\alpha-studio\tools\vocabflip\.claude\skills\vocabflip-public-deck-builder\tmp\japanese_onomatopoeia.json", "w", encoding="utf-8") as f:
    json.dump(wrapper, f, ensure_ascii=False, indent=2)

print(f"Generated {len(deck['cards'])} cards.")
