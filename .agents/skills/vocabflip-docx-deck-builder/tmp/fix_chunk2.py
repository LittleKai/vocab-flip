import json

data = [
  {"front": "Phía Nam", "front_phonetic": "南", "back": "みなみ", "tag": "noun"},
  {"front": "Phía Đông", "front_phonetic": "東", "back": "ひがし", "tag": "noun"},
  {"front": "Phía Tây", "front_phonetic": "西", "back": "にし", "tag": "noun"},
  {"front": "Phía Đông Bắc", "front_phonetic": "北東", "back": "ほくとう", "tag": "noun"},
  {"front": "Phía Tây Bắc", "front_phonetic": "北西", "back": "ほくせい", "tag": "noun"},
  {"front": "Phía Đông Nam", "front_phonetic": "南東", "back": "なんとう", "tag": "noun"},
  {"front": "Phía Tây Nam", "front_phonetic": "南西", "back": "なんせい", "tag": "noun"},
  {"front": "Thế giới", "front_phonetic": "世界", "back": "せかい", "tag": "noun"},
  {"front": "Châu Á", "front_phonetic": "アジア", "back": "アジア", "tag": "noun"},
  {"front": "Châu Âu", "front_phonetic": "ヨーロッパ", "back": "ヨーロッパ", "tag": "noun"},
  {"front": "Bắc Mỹ", "front_phonetic": "北アメリカ", "back": "きたアメリカ", "tag": "noun"},
  {"front": "Nam Mỹ", "front_phonetic": "南アメリカ", "back": "みなみアメリカ", "tag": "noun"},
  {"front": "Màu sắc", "front_phonetic": "色", "back": "いろ", "tag": "noun"},
  {"front": "Màu xanh dương", "front_phonetic": "青色", "back": "あおいろ", "tag": "noun"},
  {"front": "Màu đỏ", "front_phonetic": "赤色", "back": "あかいろ", "tag": "noun"},
  {"front": "Màu đen", "front_phonetic": "黒色", "back": "くろいろ", "tag": "noun"},
  {"front": "Màu trắng", "front_phonetic": "白色", "back": "しろいろ", "tag": "noun"},
  {"front": "Màu vàng", "front_phonetic": "黄色", "back": "きいろ", "tag": "noun"},
  {"front": "Màu nâu ( màu trà)", "front_phonetic": "茶色", "back": "ちゃいろ", "tag": "noun"},
  {"front": "Màu bạc", "front_phonetic": "銀色", "back": "ぎんいろ", "tag": "noun"},
  {"front": "Ốm, bệnh", "front_phonetic": "病気", "back": "びょうき", "tag": "noun"},
  {"front": "Cảm, cúm", "front_phonetic": "風邪", "back": "かぜ", "tag": "noun"},
  {"front": "Sốt", "front_phonetic": "熱", "back": "ねつ", "tag": "noun"},
  {"front": "Ho", "front_phonetic": "咳", "back": "せき", "tag": "noun"},
  {"front": "Phong cảnh", "front_phonetic": "景色", "back": "けしき", "tag": "noun"},
  {"front": "Không khí", "front_phonetic": "空気", "back": "くうき", "tag": "noun"},
  {"front": "Hồ", "front_phonetic": "湖", "back": "みずうみ", "tag": "noun"},
  {"front": "Gió", "front_phonetic": "風", "back": "かぜ", "tag": "noun"},
  {"front": "Biển", "front_phonetic": "海", "back": "うみ", "tag": "noun"},
  {"front": "Rừng ( thưa)", "front_phonetic": "林", "back": "はやし", "tag": "noun"},
  {"front": "Rừng (rậm)", "front_phonetic": "森", "back": "もり", "tag": "noun"},
  {"front": "Cái ao", "front_phonetic": "池", "back": "いけ", "tag": "noun"},
  {"front": "Ánh sáng", "front_phonetic": "光", "back": "ひかり", "tag": "noun"},
  {"front": "Âm thanh", "front_phonetic": "音", "back": "おと", "tag": "noun"},
  {"front": "Mặt trời", "front_phonetic": "太陽", "back": "たいよう", "tag": "noun"},
  {"front": "Mây", "front_phonetic": "雲", "back": "くも", "tag": "noun"},
  {"front": "Mùa", "front_phonetic": "季節", "back": "きせつ", "tag": "noun"},
  {"front": "Thời tiết", "front_phonetic": "天気", "back": "てんき", "tag": "noun"},
  {"front": "Dự báo thời tiết", "front_phonetic": "天気予報", "back": "てんきよほう", "tag": "noun"},
  {"front": "Mùa mưa", "front_phonetic": "梅雨", "back": "つゆ", "tag": "noun"},
  {"front": "Sở thích", "front_phonetic": "趣味", "back": "しゅみ", "tag": "noun"},
  {"front": "Mua sắm", "front_phonetic": "買い物", "back": "かいもの", "tag": "noun"},
  {"front": "Ảnh", "front_phonetic": "写真", "back": "しゃしん", "tag": "noun"},
  {"front": "Phim ( điện ảnh)", "front_phonetic": "映画", "back": "えいが", "tag": "noun"},
  {"front": "Du lich", "front_phonetic": "旅行", "back": "りょこう", "tag": "noun"},
  {"front": "Game", "front_phonetic": "ゲーム", "back": "ゲーム", "tag": "noun"},
  {"front": "Anime", "front_phonetic": "アニメ", "back": "アニメ", "tag": "noun"},
  {"front": "Truyện tranh(Nhật bản)", "front_phonetic": "漫画", "back": "まんが", "tag": "noun"},
  {"front": "Tennis", "front_phonetic": "テニス", "back": "テニス", "tag": "noun"},
  {"front": "Bóng đá", "front_phonetic": "サッカー", "back": "サッカー", "tag": "noun"},
  {"front": "Bóng rổ", "front_phonetic": "バスケットボール", "back": "バスケットボール", "tag": "noun"},
  {"front": "Gôn", "front_phonetic": "ゴルフ", "back": "ゴルフ", "tag": "noun"},
  {"front": "Bóng chày", "front_phonetic": "野球", "back": "やきゅう", "tag": "noun"},
  {"front": "Bóng bàn", "front_phonetic": "卓球", "back": "たっきゅう", "tag": "noun"},
  {"front": "Động vật", "front_phonetic": "動物", "back": "どうぶつ", "tag": "noun"},
  {"front": "Chó con", "front_phonetic": "子犬", "back": "こいぬ", "tag": "noun"},
  {"front": "Mèo con", "front_phonetic": "子猫", "back": "こねこ", "tag": "noun"},
  {"front": "Chim", "front_phonetic": "鳥", "back": "とり", "tag": "noun"},
  {"front": "Chim nhỏ", "front_phonetic": "小鳥", "back": "ことり", "tag": "noun"},
  {"front": "Cuộc triển lãm", "front_phonetic": "展覧会", "back": "てんらんかい", "tag": "noun"},
  {"front": "Buổi hòa nhạc", "front_phonetic": "コンサート", "back": "コンサート", "tag": "noun"},
  {"front": "Lễ kết hôn", "front_phonetic": "結婚式", "back": "けっこんしき", "tag": "noun"},
  {"front": "Hội thao", "front_phonetic": "運動会", "back": "うんどうかい", "tag": "noun"}
]

out = []
for item in data:
    f = item["front"]
    p = item["front_phonetic"]
    b = item["back"]
    t = item["tag"]
    
    # Generate simple example
    example = f"{p}があります。(Có {f.lower()}.)"
    if p in ["みなみ", "南", "東", "西", "北東", "北西", "南東", "南西", "世界", "アジア", "ヨーロッパ", "北アメリカ", "南アメリカ", "色", "青色", "赤色", "黒色", "白色", "黄色", "茶色", "銀色"]:
        example = f"これは{p}です。(Đây là {f.lower()}.)"
    elif "病気" in p or "風邪" in p or "熱" in p or "咳" in p:
        example = f"{p}になりました。(Tôi bị {f.lower()}.)"
    elif "買い物" in p or "旅行" in p:
        example = f"明日、{p}に行きます。(Ngày mai, tôi đi {f.lower()}.)"
    elif "写真" in p:
        example = f"{p}を撮ります。(Tôi chụp {f.lower()}.)"
    elif "映画" in p or "アニメ" in p or "漫画" in p:
        example = f"{p}を見ます。(Tôi xem {f.lower()}.)"
    elif "ゲーム" in p or "テニス" in p or "サッカー" in p or "バスケットボール" in p or "ゴルフ" in p or "野球" in p or "卓球" in p:
        example = f"{p}をします。(Tôi chơi {f.lower()}.)"
    elif "動物" in p or "子犬" in p or "子猫" in p or "鳥" in p or "小鳥" in p:
        example = f"{p}が好きです。(Tôi thích {f.lower()}.)"
        
    out.append({
        "front": f,
        "front_phonetic": p,
        "back": b,
        "examples": [example],
        "tags": ["jlpt-n4", t]
    })

with open(r'D:\Dev\NodeJS\alpha-studio\tools\vocabflip\.claude\skills\vocabflip-docx-deck-builder\tmp\chunk_2_out.json', 'w', encoding='utf-8') as f:
    json.dump(out, f, ensure_ascii=False, indent=2)
