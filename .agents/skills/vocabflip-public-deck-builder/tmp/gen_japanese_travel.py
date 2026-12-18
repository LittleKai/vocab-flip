import json
import os

cards_data = [
    # 1. Chào hỏi & Giao tiếp cơ bản
    ("おはようございます", "おはようございます", "Chào buổi sáng [ohayou gozaimasu]", "A: おはようございます。 B: おはようございます。"),
    ("こんにちは", "こんにちは", "Xin chào / Chào buổi chiều [konnichiwa]", "A: こんにちは。 B: こんにちは、いらっしゃいませ。"),
    ("こんばんは", "こんばんは", "Chào buổi tối [konbanwa]", "A: こんばんは。 B: こんばんは。"),
    ("ありがとうございます", "ありがとうございます", "Cảm ơn rất nhiều [arigatou gozaimasu]", "A: どうぞ。 B: ありがとうございます。"),
    ("すみません", "すみません", "Xin lỗi / Cho tôi hỏi [sumimasen]", "A: すみません、メニューをお願いします。"),
    ("ごめんなさい", "ごめんなさい", "Tôi xin lỗi [gomennasai]", "A: ごめんなさい。 B: いいえ、大丈夫ですよ。"),
    ("はい", "はい", "Vâng / Có [hai]", "A: ご注文はお決まりですか？ B: はい。"),
    ("いいえ", "いいえ", "Không [iie]", "A: 袋はご利用ですか？ B: いいえ、結構です。"),
    ("お願いします", "おねがいします", "Làm phiền bạn / Vui lòng [onegaishimasu]", "A: これをお願いします。 B: かしこまりました。"),
    ("わかりません", "わかりません", "Tôi không hiểu [wakarimasen]", "A: 日本語がわかりますか？ B: すみません、わかりません。"),
    ("英語が話せますか", "えいごがはなせますか", "Bạn có nói được tiếng Anh không? [eigo ga hanasemasu ka]", "A: すみません、英語が話せますか？ B: はい、少し話せます。"),
    ("もう一度言ってください", "もういちどいってください", "Xin hãy nói lại một lần nữa [mou ichido itte kudasai]", "A: もう一度言ってください。 B: はい、わかりました。"),
    ("ゆっくり話してください", "ゆっくりはなしてください", "Xin hãy nói chậm lại [yukkuri hanashite kudasai]", "A: すみません、ゆっくり話してください。"),
    ("大丈夫です", "だいじょうぶです", "Tôi ổn / Không sao đâu [daijoubu desu]", "A: お手伝いしましょうか？ B: 大丈夫です、ありがとうございます。"),
    ("結構です", "けっこうです", "Tôi đủ rồi / Không cần đâu [kekkou desu]", "A: お水のおかわりはいかがですか？ B: 結構です。"),

    # 2. Hỏi đường & Di chuyển
    ("道に迷いました", "みちにまよいました", "Tôi bị lạc đường rồi [michi ni mayoimashita]", "A: すみません、道に迷いました。"),
    ("〜はどこですか", "〜はどこですか", "〜 ở đâu vậy? [~wa doko desu ka]", "A: トイレはどこですか？ B: あちらです。"),
    ("駅はどこですか", "えきはどこですか", "Nhà ga ở đâu vậy? [eki wa doko desu ka]", "A: すみません、一番近い駅はどこですか？"),
    ("トイレはどこですか", "トイレはどこですか", "Nhà vệ sinh ở đâu? [toire wa doko desu ka]", "A: トイレはどこですか？ B: まっすぐ行って、右です。"),
    ("ここから遠いですか", "ここからとおいですか", "Từ đây đến đó có xa không? [koko kara tooi desu ka]", "A: 歩いて行けますか？ここから遠いですか？"),
    ("まっすぐ", "まっすぐ", "Đi thẳng [massugu]", "A: この道をまっすぐ行ってください。"),
    ("右", "みぎ", "Bên phải [migi]", "A: 次の角を右に曲がってください。"),
    ("左", "ひだり", "Bên trái [hidari]", "A: 左側にあります。"),
    ("近い", "ちかい", "Gần [chikai]", "A: 駅はここから近いです。"),
    ("遠い", "とおい", "Xa [tooi]", "A: 歩くには遠すぎます。"),
    ("切符売り場", "きっぷうりば", "Nơi bán vé [kippu uriba]", "A: 切符売り場はどこですか？"),
    ("この電車は〜に行きますか", "このでんしゃは〜にいきますか", "Chuyến tàu này có đi đến 〜 không? [kono densha wa ~ni ikimasu ka]", "A: この電車は新宿に行きますか？ B: はい、行きます。"),
    ("降ります", "おります", "Tôi muốn xuống [orimasu]", "A: 次の駅で降ります。"),
    ("タクシー乗り場", "タクシーのりば", "Điểm đón taxi [takushii noriba]", "A: タクシー乗り場はあそこです。"),
    ("地図を書いてくれますか", "ちずをかいてくれますか", "Bạn có thể vẽ bản đồ giúp tôi được không? [chizu o kaite kuremasu ka]", "A: すみません、地図を書いてくれますか？"),

    # 3. Mua sắm
    ("いくらですか", "いくらですか", "Cái này bao nhiêu tiền? [ikura desu ka]", "A: これはいくらですか？ B: 千円です。"),
    ("これをお願いします", "これをおねがいします", "Tôi lấy cái này [kore o onegaishimasu]", "A: これをお願いします。 B: ありがとうございます。"),
    ("カードは使えますか", "カードはつかえますか", "Có thể thanh toán bằng thẻ không? [kaado wa tsukaemasu ka]", "A: クレジットカードは使えますか？ B: はい、使えます。"),
    ("現金", "げんきん", "Tiền mặt [genkin]", "A: 現金のみになります。"),
    ("もっと安いのはありますか", "もっとやすいのはありますか", "Có cái nào rẻ hơn không? [motto yasui no wa arimasu ka]", "A: もっと安いのはありますか？ B: こちらはいかがですか？"),
    ("試着してもいいですか", "しちゃくしてもいいですか", "Tôi có thể mặc thử được không? [shichaku shite mo ii desu ka]", "A: 試着してもいいですか？ B: はい、どうぞ。あちらです。"),
    ("大きいサイズ", "おおきいサイズ", "Kích cỡ lớn hơn [ookii saizu]", "A: もう少し大きいサイズはありますか？"),
    ("小さいサイズ", "ちいさいサイズ", "Kích cỡ nhỏ hơn [chiisai saizu]", "A: 小さいサイズをお願いします。"),
    ("違う色", "ちがういろ", "Màu khác [chigau iro]", "A: 違う色はありますか？ B: はい、赤と青があります。"),
    ("これを見せてください", "これをみせてください", "Cho tôi xem cái này [kore o misete kudasai]", "A: その時計を見せてください。"),
    ("免税できますか", "めんぜいできますか", "Có được miễn thuế không? [menzei dekimasu ka]", "A: 免税できますか？ B: はい、パスポートをお願いします。"),
    ("パスポート", "パスポート", "Hộ chiếu [pasupooto]", "A: パスポートを見せてください。"),
    ("袋はいりません", "ふくろはいりません", "Tôi không cần túi [fukuro wa irimasen]", "A: 袋はお付けしますか？ B: いいえ、袋はいりません。"),
    ("お土産", "おみやげ", "Quà lưu niệm [omiyage]", "A: 日本のお土産を探しています。"),
    ("見てるだけです", "みてるだけです", "Tôi chỉ xem thôi [miteru dake desu]", "A: いらっしゃいませ。 B: ありがとう、見てるだけです。"),

    # 4. Ăn uống / Nhà hàng
    ("メニューをお願いします", "メニューをおねがいします", "Cho tôi xem thực đơn [menyuu o onegaishimasu]", "A: すみません、メニューをお願いします。"),
    ("英語のメニューはありますか", "えいごのメニューはありますか", "Có thực đơn tiếng Anh không? [eigo no menyuu wa arimasu ka]", "A: 英語のメニューはありますか？ B: はい、こちらです。"),
    ("注文をお願いします", "ちゅうもんをおねがいします", "Tôi muốn gọi món [chuumon o onegaishimasu]", "A: すみません、注文をお願いします。"),
    ("おすすめは何ですか", "おすすめはなんですか", "Bạn có gợi ý món nào không? [osusume wa nan desu ka]", "A: おすすめは何ですか？ B: ラーメンがおすすめです。"),
    ("これをください", "これをください", "Cho tôi món này [kore o kudasai]", "A: これとこれをください。"),
    ("水をお願いします", "みずをおねがいします", "Cho tôi xin nước uống [mizu o onegaishimasu]", "A: お水をお願いします。 B: かしこまりました。"),
    ("アレルギーがあります", "アレルギーがあります", "Tôi bị dị ứng [arergii ga arimasu]", "A: ピーナッツのアレルギーがあります。"),
    ("肉抜きでお願いします", "にくぬきでおねがいします", "Làm ơn không cho thịt [nikunuki de onegaishimasu]", "A: 豚肉抜きでお願いします。"),
    ("辛くしないでください", "からくしないでください", "Xin đừng làm cay [karaku shinaide kudasai]", "A: 辛くしないでください。"),
    ("いただきます", "いただきます", "Mời mọi người dùng bữa / Cảm ơn vì bữa ăn [itadakimasu]", "A: いただきます。"),
    ("ごちそうさまでした", "ごちそうさまでした", "Cảm ơn vì bữa ăn ngon [gochisousama deshita]", "A: ごちそうさまでした。とても美味しかったです。"),
    ("お会計をお願いします", "おかいけいをおねがいします", "Làm ơn cho tôi thanh toán [okaikei o onegaishimasu]", "A: お会計をお願いします。 B: レジでお願いします。"),
    ("別々に払えますか", "べつべつにはらえますか", "Chúng tôi có thể trả riêng được không? [betsubetsu ni haraemasu ka]", "A: 別々に払えますか？ B: はい、大丈夫です。"),
    ("美味しいです", "おいしいです", "Ngon lắm [oishii desu]", "A: 美味しいですか？ B: はい、とても美味しいです。"),
    ("持ち帰りで", "もちかえりで", "Mua mang về [mochikaeri de]", "A: 持ち帰りでお願いします。"),

    # 5. Khách sạn
    ("チェックインをお願いします", "チェックインをおねがいします", "Tôi muốn nhận phòng [chekkuin o onegaishimasu]", "A: チェックインをお願いします。予約したジョンです。"),
    ("チェックアウトをお願いします", "チェックアウトをおねがいします", "Tôi muốn trả phòng [chekkuauto o onegaishimasu]", "A: チェックアウトをお願いします。"),
    ("予約しています", "よやくしています", "Tôi đã đặt phòng trước [yoyaku shite imasu]", "A: インターネットで予約しています。"),
    ("荷物を預かってもらえますか", "にもつをあずかってもらえますか", "Có thể giữ hành lý giúp tôi không? [nimotsu o azukatte moraemasu ka]", "A: チェックインまで荷物を預かってもらえますか？"),
    ("Wi-Fiのパスワードは何ですか", "ワイファイのパスワードはなんですか", "Mật khẩu Wi-Fi là gì? [waifai no pasuwaado wa nan desu ka]", "A: Wi-Fiのパスワードは何ですか？ B: 部屋の鍵に書いてあります。"),
    ("部屋の鍵", "へやのかぎ", "Chìa khóa phòng [heya no kagi]", "A: 部屋の鍵を忘れました。"),
    ("朝食は何時からですか", "ちょうしょくはなんじからですか", "Bữa sáng bắt đầu từ mấy giờ? [choushoku wa nanji kara desu ka]", "A: 朝食は何時からですか？ B: 7時からです。"),
    ("部屋を掃除してください", "へやをそうじしてください", "Xin hãy dọn phòng giúp tôi [heya o souji shite kudasai]", "A: 部屋を掃除してください。"),
    ("タオルをもう一枚ください", "タオルをもういちまいくてください", "Cho tôi thêm một cái khăn tắm [taoru o mou ichimai kudasai]", "A: すみません、タオルをもう一枚ください。"),
    ("禁煙室", "きんえんしつ", "Phòng không hút thuốc [kin'enshitsu]", "A: 禁煙室をお願いします。"),

    # 6. Trường hợp khẩn cấp
    ("助けて！", "たすけて！", "Cứu tôi với! / Giúp tôi với! [tasukete!]", "A: 助けて！誰か来てください！"),
    ("警察を呼んでください", "けいさつをよんでください", "Hãy gọi cảnh sát giúp tôi [keisatsu o yonde kudasai]", "A: 泥棒です！警察を呼んでください。"),
    ("救急車を呼んでください", "きゅうきゅうしゃをよんでください", "Hãy gọi xe cứu thương giúp tôi [kyuukyuusha o yonde kudasai]", "A: けがをしました。救急車を呼んでください。"),
    ("病院はどこですか", "びょういんはどこですか", "Bệnh viện ở đâu? [byouin wa doko desu ka]", "A: 具合が悪いです。病院はどこですか？"),
    ("具合が悪いです", "ぐあいがわるいです", "Tôi cảm thấy không khỏe [guai ga warui desu]", "A: 具合が悪いです。少し休ませてください。"),
    ("パスポートをなくしました", "パスポートをなくしました", "Tôi đã làm mất hộ chiếu [pasupooto o nakushimashita]", "A: パスポートをなくしました。大使館はどこですか？"),
    ("財布を盗まれました", "さいふをぬすまれました", "Tôi bị trộm mất ví [saifu o nusumaremashita]", "A: 電車で財布を盗まれました。"),
    ("痛いです", "いたいです", "Đau quá [itai desu]", "A: どこが痛いですか？ B: お腹が痛いです。"),
    ("薬局はどこですか", "やっきょくはどこですか", "Hiệu thuốc ở đâu? [yakkyoku wa doko desu ka]", "A: 頭痛薬が欲しいです。薬局はどこですか？"),
    ("大使館", "たいしかん", "Đại sứ quán [taishikan]", "A: ベトナム大使館に連絡したいです。")
]

deck = {
    "name": "Tiếng Nhật Giao Tiếp Du Lịch Thần Tốc",
    "description": "Tổng hợp 80 mẫu câu và từ vựng sinh tồn cực kỳ hữu ích khi đi du lịch, ăn uống, mua sắm tại Nhật Bản.",
    "source_language": "ja",
    "target_language": "vi",
    "category": "travel",
    "tags": ["travel", "conversation", "japanese", "survival"],
    "is_public": True,
    "front_fields": ["word", "phonetic"],
    "back_fields": ["meaning", "example"],
    "cards": []
}

for front, phonetic, back, example in cards_data:
    card = {
        "front": front,
        "front_phonetic": phonetic,
        "back": back,
        "examples": example
    }
    deck["cards"].append(card)

out_path = r"D:\Dev\NodeJS\alpha-studio\tools\vocabflip\.claude\skills\vocabflip-public-deck-builder\tmp\travel_japanese_survival.json"
os.makedirs(os.path.dirname(out_path), exist_ok=True)
with open(out_path, "w", encoding="utf-8") as f:
    json.dump(deck, f, ensure_ascii=False, indent=2)

print(f"Created {len(deck['cards'])} cards in {out_path}")
