# Bộ Prompt Tạo Deck Cho VocabFlip Public Deck Builder

Tài liệu này chứa bộ prompts mẫu dùng để yêu cầu AI (sử dụng skill tại `D:\Dev\NodeJS\alpha-studio\tools\vocabflip\.claude\skills\vocabflip-public-deck-builder`) tạo các bộ thẻ từ vựng (deck) chất lượng cao cho ứng dụng VocabFlip. 

Mỗi prompt được thiết kế chi tiết để AI hiểu rõ:
- Ngôn ngữ nguồn (`source_language`) và ngôn ngữ đích (`target_language` là `vi`).
- Cấu trúc JSON chuẩn chỉnh theo [deck-import-format.md](file:///D:/Dev/NodeJS/alpha-studio/tools/vocabflip/.claude/skills/vocabflip-public-deck-builder/references/deck-import-format.md).
- Quy chuẩn chất lượng theo [quality-checklist.md](file:///D:/Dev/NodeJS/alpha-studio/tools/vocabflip/.claude/skills/vocabflip-public-deck-builder/references/quality-checklist.md).
- Cách phân bổ thẻ, xử lý phát âm (`front_phonetic`), ví dụ thực tế, và loại bỏ hoàn toàn phần ghi chú (`notes`).
- Yêu cầu lưu file vào thư mục `tmp` và đề xuất từ khóa tìm kiếm ảnh bìa (cover image).

---

## 1. Tiếng Anh (English - 5 Prompts)

### Prompt 1: Từ vựng TOEIC Core (Chủ đề Văn phòng & Giao tiếp Công sở)
```text
Hãy sử dụng skill tại đường dẫn D:\Dev\NodeJS\alpha-studio\tools\vocabflip\.claude\skills\vocabflip-public-deck-builder để thiết kế một bộ thẻ từ vựng chất lượng cao về chủ đề "Từ vựng TOEIC cốt lõi - Giao tiếp Công sở".

Thông tin chi tiết:
- Số lượng thẻ: Khoảng 100 từ vựng cốt lõi thường gặp trong bài thi TOEIC và giao tiếp văn phòng (chia theo các nhóm nhỏ: họp hành, nhân sự, tài chính, đàm phán).
- Ngôn ngữ: en -> vi.
- Category: "toeic"
- Tags: ["toeic", "business", "office"]
- Deck Name (tiếng Việt): "Từ vựng TOEIC Cốt Lõi - Văn Phòng & Công Sở"
- Deck Description (tiếng Việt): "Tổng hợp 100 từ vựng TOEIC thông dụng nhất trong môi trường công sở, có kèm phiên âm IPA, dịch nghĩa tự nhiên và ví dụ minh họa sinh động."

Yêu cầu kỹ thuật & chất lượng (KHÔNG TẠO PHẦN NOTES):
1. Cấu trúc JSON tuân thủ chính xác định dạng import:
   - "front_fields": ["word", "phonetic"]
   - "back_fields": ["meaning", "example"]
   - "image_display_mode": "none" (vì không dùng ảnh cho từng card)
   - "image_path": để trống/null (chờ điền link cover sau khi tìm kiếm)
2. Mỗi card cần có (Tuyệt đối không tạo trường "notes"):
   - "front": Từ vựng tiếng Anh.
   - "front_phonetic": Phiên âm IPA chuẩn Mỹ (ví dụ: /ˈmitɪŋ/).
   - "back": Nghĩa tiếng Việt tự nhiên, chính xác kèm từ loại (ví dụ: "cuộc họp (n)").
   - "examples": 1 câu ví dụ tiếng Anh tự nhiên liên quan đến công sở, không dùng ví dụ quá phức tạp.
3. Đảm bảo lọc trùng lặp và phân chia từ vựng đồng đều theo các nhóm nhỏ.
4. Gợi ý 3 từ khóa tìm kiếm Google Images tối ưu để lấy ảnh bìa chất lượng cao làm cover (kích thước đề xuất 200px width).
5. Lưu file JSON kết quả vào thư mục: D:\Dev\NodeJS\alpha-studio\tools\vocabflip\.claude\skills\vocabflip-public-deck-builder\tmp\toeic_core_office.json
```

### Prompt 2: Từ vựng IELTS Academic (Chủ đề Môi trường & Công nghệ)
```text
Hãy sử dụng skill tại đường dẫn D:\Dev\NodeJS\alpha-studio\tools\vocabflip\.claude\skills\vocabflip-public-deck-builder để thiết kế một bộ thẻ từ vựng học thuật chủ đề "IELTS Academic - Environment & Technology".

Thông tin chi tiết:
- Số lượng thẻ: Khoảng 100 từ vựng nâng cao thường xuất hiện trong phần IELTS Reading & Writing thuộc chủ đề Môi trường (Environment) và Công nghệ (Technology).
- Ngôn ngữ: en -> vi.
- Category: "ielts"
- Tags: ["ielts", "academic", "environment", "technology"]
- Deck Name (tiếng Việt): "Từ vựng IELTS Academic - Môi trường & Công nghệ"
- Deck Description (tiếng Việt): "100 từ vựng học thuật nâng cao thuộc chủ đề Môi trường và Công nghệ, giúp bứt phá band điểm IELTS Reading và Writing."

Yêu cầu kỹ thuật & chất lượng (KHÔNG TẠO PHẦN NOTES):
1. Cấu trúc JSON tuân thủ chính xác định dạng import:
   - "front_fields": ["word", "phonetic"]
   - "back_fields": ["meaning", "example"]
   - "image_display_mode": "none"
   - "image_path": để trống/null
2. Mỗi card cần có (Tuyệt đối không tạo trường "notes"):
   - "front": Từ vựng/cụm từ học thuật.
   - "front_phonetic": Phiên âm IPA chuẩn.
   - "back": Nghĩa tiếng Việt dịch tự nhiên theo văn cảnh học thuật (ví dụ: "sự đa dạng sinh học (n)").
   - "examples": 1 câu ví dụ học thuật chuẩn văn phong IELTS.
3. Đảm bảo từ vựng thuộc danh sách học thuật uy tín (như Cambridge, Oxford).
4. Gợi ý 3 từ khóa tìm kiếm ảnh bìa liên quan đến môi trường/công nghệ.
5. Lưu file JSON kết quả vào thư mục: D:\Dev\NodeJS\alpha-studio\tools\vocabflip\.claude\skills\vocabflip-public-deck-builder\tmp\ielts_academic_env_tech.json
```

### Prompt 3: Cụm Động Từ Thông Dụng (Phrasal Verbs)
```text
Hãy sử dụng skill tại đường dẫn D:\Dev\NodeJS\alpha-studio\tools\vocabflip\.claude\skills\vocabflip-public-deck-builder để thiết kế bộ thẻ chuyên đề "Cụm Động Từ Tiếng Anh Thông Dụng - Phrasal Verbs".

Thông tin chi tiết:
- Số lượng thẻ: Khoảng 80 cụm động từ (phrasal verbs) phổ biến nhất (gom theo động từ gốc thông dụng như get, take, look, go, put...).
- Ngôn ngữ: en -> vi.
- Category: "daily"
- Tags: ["english", "phrasal-verbs", "grammar", "daily"]
- Deck Name (tiếng Việt): "Cụm Động Từ Tiếng Anh Thông Dụng - Phrasal Verbs"
- Deck Description (tiếng Việt): "Tổng hợp 80 cụm động từ (phrasal verbs) phổ biến nhất trong giao tiếp tiếng Anh kèm ví dụ minh họa và dịch nghĩa tự nhiên."

Yêu cầu kỹ thuật & chất lượng (KHÔNG TẠO PHẦN NOTES):
1. Cấu trúc JSON tuân thủ chính xác định dạng import:
   - "front_fields": ["word", "phonetic"]
   - "back_fields": ["meaning", "example"]
   - "image_display_mode": "none"
   - "image_path": để trống/null
2. Mỗi card cần có (Tuyệt đối không tạo trường "notes"):
   - "front": Cụm động từ (ví dụ: look after, get along, put off).
   - "front_phonetic": Phiên âm IPA chuẩn cho cụm từ.
   - "back": Nghĩa tiếng Việt tự nhiên và chính xác theo ngữ cảnh thông dụng.
   - "examples": 1 câu ví dụ tiếng Anh thực tế chỉ rõ cách dùng cụm động từ này.
3. Gợi ý 3 từ khóa tìm kiếm ảnh bìa Google Images để lấy hình ảnh làm cover.
4. Lưu file JSON kết quả vào thư mục: D:\Dev\NodeJS\alpha-studio\tools\vocabflip\.claude\skills\vocabflip-public-deck-builder\tmp\english_phrasal_verbs.json
```

### Prompt 4: Tiếng Anh Giao Tiếp Du Lịch (Travel English)
```text
Hãy sử dụng skill tại đường dẫn D:\Dev\NodeJS\alpha-studio\tools\vocabflip\.claude\skills\vocabflip-public-deck-builder để thiết kế bộ thẻ từ vựng và câu nói "Tiếng Anh Giao Tiếp Du Lịch".

Thông tin chi tiết:
- Số lượng thẻ: Khoảng 80 câu hội thoại và cụm từ thiết yếu cho các tình huống du lịch (sân bay, khách sạn, nhà hàng, hỏi đường, mua sắm, khẩn cấp).
- Ngôn ngữ: en -> vi.
- Category: "travel"
- Tags: ["english", "travel", "conversation", "survival"]
- Deck Name (tiếng Việt): "Tiếng Anh Giao Tiếp Du Lịch Thần Tốc"
- Deck Description (tiếng Việt): "Cung cấp 80 từ vựng và mẫu câu giao tiếp tiếng Anh thiết yếu nhất để bạn tự tin đi du lịch nước ngoài."

Yêu cầu kỹ thuật & chất lượng (KHÔNG TẠO PHẦN NOTES):
1. Cấu trúc JSON tuân thủ chính xác định dạng import:
   - "front_fields": ["word", "phonetic"]
   - "back_fields": ["meaning", "example"]
   - "image_display_mode": "none"
   - "image_path": để trống/null
2. Mỗi card cần có (Tuyệt đối không tạo trường "notes"):
   - "front": Cụm từ hoặc câu nói giao tiếp bằng tiếng Anh.
   - "front_phonetic": Phiên âm IPA chuẩn cho câu hoặc từ khóa chính.
   - "back": Nghĩa tiếng Việt dịch tự nhiên, phù hợp với ngữ cảnh giao tiếp du lịch lịch sự.
   - "examples": Một mẫu phản hồi thông thường hoặc câu trả lời đi kèm.
3. Gợi ý 3 từ khóa tìm kiếm ảnh bìa liên quan đến du lịch/vantage points toàn cầu.
4. Lưu file JSON kết quả vào thư mục: D:\Dev\NodeJS\alpha-studio\tools\vocabflip\.claude\skills\vocabflip-public-deck-builder\tmp\english_travel_essentials.json
```

### Prompt 5: Thành Ngữ & Từ Lóng Tiếng Anh Giao Tiếp (Slang & Idioms)
```text
Hãy sử dụng skill tại đường dẫn D:\Dev\NodeJS\alpha-studio\tools\vocabflip\.claude\skills\vocabflip-public-deck-builder để xây dựng bộ thẻ từ vựng "Thành ngữ & Từ lóng tiếng Anh".

Thông tin chi tiết:
- Số lượng thẻ: Khoảng 60 thành ngữ (idioms) và từ lóng (slang) thịnh hành nhất trong đời sống Mỹ (với lưu ý về độ phù hợp xã hội).
- Ngôn ngữ: en -> vi.
- Category: "slang"
- Tags: ["english", "slang", "idioms", "conversational"]
- Deck Name (tiếng Việt): "Thành Ngữ & Từ Lóng Tiếng Anh Giao Tiếp"
- Deck Description (tiếng Việt): "Khám phá 60 thành ngữ và từ lóng tiếng Anh siêu phổ biến để nói chuyện tự nhiên và gần gũi như người bản xứ."

Yêu cầu kỹ thuật & chất lượng (KHÔNG TẠO PHẦN NOTES):
1. Cấu trúc JSON tuân thủ chính xác định dạng import:
   - "front_fields": ["word", "phonetic"]
   - "back_fields": ["meaning", "example"]
   - "image_display_mode": "none"
   - "image_path": để trống/null
2. Mỗi card cần có (Tuyệt đối không tạo trường "notes"):
   - "front": Thành ngữ hoặc từ lóng tiếng Anh (ví dụ: spill the beans, piece of cake, ghost someone).
   - "front_phonetic": Phiên âm IPA chuẩn.
   - "back": Nghĩa tiếng Việt tương đương, diễn tả đúng sắc thái cảm xúc hoặc ẩn ý đằng sau.
   - "examples": 1 câu ví dụ tiếng Anh đời thường thể hiện rõ ngữ cảnh dùng từ.
3. Gợi ý 3 từ khóa tìm kiếm ảnh bìa mang phong cách trẻ trung, vui nhộn.
4. Lưu file JSON kết quả vào thư mục: D:\Dev\NodeJS\alpha-studio\tools\vocabflip\.claude\skills\vocabflip-public-deck-builder\tmp\english_slang_idioms.json
```

---

## 2. Tiếng Nhật (Japanese - 5 Prompts)

### Prompt 1: Từ vựng JLPT N5 Đời Sống Hàng Ngày
```text
Hãy sử dụng skill tại đường dẫn D:\Dev\NodeJS\alpha-studio\tools\vocabflip\.claude\skills\vocabflip-public-deck-builder để tạo một bộ từ vựng JLPT N5 chất lượng cao phục vụ đời sống hàng ngày.

Thông tin chi tiết:
- Số lượng thẻ: Khoảng 80 từ vựng N5 thông dụng nhất (chào hỏi, gia đình, ăn uống, thời gian).
- Ngôn ngữ: ja -> vi.
- Category: "jlpt_n5"
- Tags: ["jlpt", "n5", "daily", "japanese"]
- Deck Name (tiếng Việt): "Từ vựng JLPT N5 - Đời sống hàng ngày"
- Deck Description (tiếng Việt): "Bộ từ vựng tiếng Nhật cơ bản trình độ JLPT N5 về chủ đề giao tiếp hàng ngày, ăn uống và sinh hoạt."

Yêu cầu kỹ thuật & chất lượng (KHÔNG TẠO PHẦN NOTES):
1. Cấu trúc JSON tuân thủ định dạng import:
   - "front_fields": ["word", "phonetic"]
   - "back_fields": ["meaning", "example"]
   - "image_display_mode": "none"
   - "image_path": để trống/null
2. Mỗi card cần có (Tuyệt đối không tạo trường "notes"):
   - "front": Từ vựng viết bằng Kanji (nếu có) hoặc Hiragana/Katakana.
   - "front_phonetic": Cách đọc bằng Hiragana toàn bộ (đối với từ có Kanji). Nếu từ gốc chỉ có Hiragana thì ghi giống hoặc để trống.
   - "back": Nghĩa tiếng Việt tự nhiên kèm từ loại và Romaji ngắn gọn nếu cần (ví dụ: "gia đình [kazoku] (n)").
   - "examples": 1 câu ví dụ đơn giản trình độ N5 kèm dịch nghĩa tiếng Việt trực tiếp sau câu ví dụ.
3. Tham khảo các nguồn uy tín như Jisho, JMdict.
4. Gợi ý từ khóa tìm ảnh bìa mang phong cách Nhật Bản ấm cúng hoặc đời sống.
5. Lưu file JSON vào thư mục: D:\Dev\NodeJS\alpha-studio\tools\vocabflip\.claude\skills\vocabflip-public-deck-builder\tmp\jlpt_n5_daily.json
```

### Prompt 2: Động từ và Tính từ JLPT N3 Thiết Yếu
```text
Hãy sử dụng skill tại đường dẫn D:\Dev\NodeJS\alpha-studio\tools\vocabflip\.claude\skills\vocabflip-public-deck-builder để tạo một bộ thẻ từ vựng tập trung vào "Động từ và Tính từ JLPT N3 thiết yếu".

Thông tin chi tiết:
- Số lượng thẻ: Khoảng 120 thẻ (gồm 60 động từ và 60 tính từ đuôi い/な ở trình độ trung cấp N3).
- Ngôn ngữ: ja -> vi.
- Category: "jlpt_n3"
- Tags: ["jlpt", "n3", "verbs", "adjectives"]
- Deck Name (tiếng Việt): "Động từ & Tính từ JLPT N3 Thiết Yếu"
- Deck Description (tiếng Việt): "Tuyển tập 120 động từ và tính từ trung cấp N3 quan trọng nhất, giúp làm chủ các bài đọc hiểu và ngữ pháp."

Yêu cầu kỹ thuật & chất lượng (KHÔNG TẠO PHẦN NOTES):
1. Cấu trúc JSON chuẩn, "front_fields" là ["word", "phonetic"], "back_fields" là ["meaning", "example"].
2. Mỗi card cần có (Tuyệt đối không tạo trường "notes"):
   - "front": Kanji + Okurigana của động từ/tính từ (ví dụ: 伝える, 珍しい).
   - "front_phonetic": Cách đọc Furigana toàn bộ bằng Kana (ví dụ: つたえる, めずらしい).
   - "back": Nghĩa tiếng Việt tự nhiên kèm phân loại từ (ví dụ: "truyền đạt (tha động từ)").
   - "examples": 1 câu ví dụ tiếng Nhật tự nhiên ở trình độ N3, sử dụng đúng thể chia của từ.
3. Gợi ý từ khóa tìm cover ảnh minh họa liên quan đến học tập hoặc ngôn ngữ Nhật Bản.
4. Lưu file JSON vào thư mục: D:\Dev\NodeJS\alpha-studio\tools\vocabflip\.claude\skills\vocabflip-public-deck-builder\tmp\jlpt_n3_verbs_adjs.json
```

### Prompt 3: Tiếng Nhật Giao Tiếp Khi Đi Du Lịch (Travel Japanese)
```text
Hãy sử dụng skill tại đường dẫn D:\Dev\NodeJS\alpha-studio\tools\vocabflip\.claude\skills\vocabflip-public-deck-builder để thiết kế bộ thẻ hội thoại/cụm từ "Tiếng Nhật Giao Tiếp Du Lịch".

Thông tin chi tiết:
- Số lượng thẻ: Khoảng 80 câu hội thoại và cụm từ ngắn thực tế khi đi du lịch Nhật Bản (hỏi đường, mua sắm, gọi món ăn, khách sạn, trường hợp khẩn cấp).
- Ngôn ngữ: ja -> vi.
- Category: "travel"
- Tags: ["travel", "conversation", "japanese", "survival"]
- Deck Name (tiếng Việt): "Tiếng Nhật Giao Tiếp Du Lịch Thần Tốc"
- Deck Description (tiếng Việt): "Tổng hợp 80 mẫu câu và từ vựng sinh tồn cực kỳ hữu ích khi đi du lịch, ăn uống, mua sắm tại Nhật Bản."

Yêu cầu kỹ thuật & chất lượng (KHÔNG TẠO PHẦN NOTES):
1. Cấu trúc JSON chuẩn, "front_fields" là ["word", "phonetic"], "back_fields" là ["meaning", "example"].
2. Mỗi card cần có (Tuyệt đối không tạo trường "notes"):
   - "front": Mẫu câu/từ vựng bằng chữ Nhật thông dụng (có kanji kèm kana).
   - "front_phonetic": Cách đọc Hiragana đầy đủ để người dùng nghe/đọc theo dễ dàng.
   - "back": Nghĩa tiếng Việt dịch tự nhiên, lịch sự kèm Romaji (ví dụ: "Xin vui lòng cho tôi cái này [kore o kudasai]").
   - "examples": Câu phản hồi thường gặp từ người bản xứ hoặc ví dụ thực tế trong hội thoại.
3. Đảm bảo các câu giao tiếp tự nhiên, thực tế, tránh các cấu trúc quá sách vở.
4. Gợi ý 3 từ khóa tìm kiếm ảnh bìa chủ đề du lịch Nhật Bản (như núi Phú Sĩ, cổng Tori, tàu Shinkansen).
5. Lưu file JSON vào thư mục: D:\Dev\NodeJS\alpha-studio\tools\vocabflip\.claude\skills\vocabflip-public-deck-builder\tmp\travel_japanese_survival.json
```

### Prompt 4: Hán Tự Ghép (Jukugo) Trình độ JLPT N4 - N3
```text
Hãy sử dụng skill tại đường dẫn D:\Dev\NodeJS\alpha-studio\tools\vocabflip\.claude\skills\vocabflip-public-deck-builder để thiết kế bộ thẻ từ vựng "Hán tự ghép (Jukugo) N4 - N3".

Thông tin chi tiết:
- Số lượng thẻ: Khoảng 100 từ ghép từ 2 Kanji trở lên thuộc trình độ N4 và N3, được gom nhóm theo cách đọc hoặc gốc từ chung.
- Ngôn ngữ: ja -> vi.
- Category: "jlpt"
- Tags: ["jlpt", "kanji", "jukugo", "n3", "n4"]
- Deck Name (tiếng Việt): "Hán Tự Ghép (Jukugo) Tiếng Nhật N4 - N3"
- Deck Description (tiếng Việt): "100 từ ghép Kanji thông dụng trình độ N4-N3, giúp tăng vốn từ vựng Hán tự và phản xạ đọc hiểu nhanh chóng."

Yêu cầu kỹ thuật & chất lượng (KHÔNG TẠO PHẦN NOTES):
1. Cấu trúc JSON chuẩn, "front_fields" là ["word", "phonetic"], "back_fields" là ["meaning", "example"].
2. Mỗi card cần có (Tuyệt đối không tạo trường "notes"):
   - "front": Từ ghép Kanji (ví dụ: 準備, 経験).
   - "front_phonetic": Cách đọc âm On'yomi bằng Hiragana (ví dụ: じゅんび, けいけん).
   - "back": Nghĩa tiếng Việt chuẩn xác kèm âm Hán-Việt (ví dụ: "chuẩn bị [Chuẩn Bị], kinh nghiệm [Kinh Nghiệm]").
   - "examples": 1 câu ví dụ sử dụng từ ghép này trong ngữ cảnh công việc hoặc đời sống.
3. Kiểm tra kỹ cách đọc âm ôn/khôn tránh nhầm lẫn giữa các từ đồng dạng.
4. Gợi ý từ khóa tìm cover ảnh liên quan đến thư pháp hoặc chữ viết Kanji.
5. Lưu file JSON vào thư mục: D:\Dev\NodeJS\alpha-studio\tools\vocabflip\.claude\skills\vocabflip-public-deck-builder\tmp\japanese_jukugo_n4_n3.json
```

### Prompt 5: Từ Lấy Tiếng Nhật Giao Tiếp (Onomatopoeia)
```text
Hãy sử dụng skill tại đường dẫn D:\Dev\NodeJS\alpha-studio\tools\vocabflip\.claude\skills\vocabflip-public-deck-builder để xây dựng bộ thẻ từ vựng "Từ lấy tiếng Nhật giao tiếp (Onomatopoeia)".

Thông tin chi tiết:
- Số lượng thẻ: Khoảng 60 từ lấy mô phỏng âm thanh (Giseigo) và trạng thái (Gitaigo) phổ biến nhất trong phim ảnh, anime và giao tiếp hàng ngày.
- Ngôn ngữ: ja -> vi.
- Category: "daily"
- Tags: ["daily", "slang", "onomatopoeia", "conversational"]
- Deck Name (tiếng Việt): "Từ Lấy Tiếng Nhật Giao Tiếp - Onomatopoeia"
- Deck Description (tiếng Việt): "Giải mã 60 từ tượng thanh và tượng hình thú vị nhất thường xuyên xuất hiện trong giao tiếp hàng ngày của người Nhật."

Yêu cầu kỹ thuật & chất lượng (KHÔNG TẠO PHẦN NOTES):
1. Cấu trúc JSON chuẩn, "front_fields" là ["word", "phonetic"], "back_fields" là ["meaning", "example"].
2. Mỗi card cần có (Tuyệt đối không tạo trường "notes"):
   - "front": Từ lấy thường viết bằng Hiragana hoặc Katakana (ví dụ: どきどき, ペラペラ).
   - "front_phonetic": Cách đọc Kana (hoặc giữ nguyên nếu đã viết bằng Kana).
   - "back": Nghĩa tiếng Việt biểu thị trạng thái hoặc âm thanh tương đương một cách tự nhiên nhất kèm giải thích bối cảnh sử dụng ngắn gọn (ví dụ: "hồi hộp, tim đập thình thịch (thể hiện sự lo lắng hoặc phấn khích)").
   - "examples": 1 câu ví dụ sinh động.
3. Gợi ý từ khóa tìm ảnh bìa mang phong cách hoạt họa dễ thương, năng động.
4. Lưu file JSON vào thư mục: D:\Dev\NodeJS\alpha-studio\tools\vocabflip\.claude\skills\vocabflip-public-deck-builder\tmp\japanese_onomatopoeia.json
```

---

## 3. Tiếng Trung (Chinese - 5 Prompts)

### Prompt 1: Từ Vựng HSK 1 Căn Bản Cho Người Mới Học
```text
Hãy sử dụng skill tại đường dẫn D:\Dev\NodeJS\alpha-studio\tools\vocabflip\.claude\skills\vocabflip-public-deck-builder để tạo một bộ từ vựng cơ bản "HSK 1 - Hành trang cho người mới bắt đầu".

Thông tin chi tiết:
- Số lượng thẻ: Khoảng 80 từ vựng cốt lõi trong danh sách HSK 1 mới nhất (số đếm, đại từ nhân xưng, vật dụng, gia đình).
- Ngôn ngữ: zh -> vi.
- Category: "hsk_1"
- Tags: ["hsk", "hsk1", "beginner", "chinese"]
- Deck Name (tiếng Việt): "Từ Vựng HSK 1 Cốt Lõi - Tiếng Trung Sơ Cấp"
- Deck Description (tiếng Việt): "Trọn bộ từ vựng HSK 1 căn bản dành cho người mới bắt đầu học tiếng Trung, kèm phiên âm Pinyin, âm Hán Việt và ví dụ dễ hiểu."

Yêu cầu kỹ thuật & chất lượng (KHÔNG TẠO PHẦN NOTES):
1. Cấu trúc JSON tuân thủ chính xác định dạng import:
   - "front_fields": ["word", "phonetic"]
   - "back_fields": ["meaning", "example"]
   - "image_display_mode": "none"
   - "image_path": để trống/null
2. Mỗi card cần có (Tuyệt đối không tạo trường "notes"):
   - "front": Chữ Hán giản thể (Simplified Chinese).
   - "front_phonetic": Phiên âm Pinyin kèm dấu thanh chuẩn xác (ví dụ: nǐ hǎo, xuéshēng).
   - "back": Nghĩa tiếng Việt tự nhiên kèm theo âm Hán Việt và từ loại (ví dụ: "học sinh [Học Sinh] (n)").
   - "examples": 1 câu ví dụ đơn giản sơ cấp kèm nghĩa tiếng Việt dịch ngay sau đó.
3. Xác minh kỹ dấu thanh của Pinyin, đặc biệt là các biến điệu (như biến điệu của 一, 不, hoặc thanh nhẹ).
4. Gợi ý từ khóa tìm kiếm ảnh bìa mang đậm nét văn hóa Trung Hoa hoặc học tập.
5. Lưu file JSON vào thư mục: D:\Dev\NodeJS\alpha-studio\tools\vocabflip\.claude\skills\vocabflip-public-deck-builder\tmp\hsk1_core_beginner.json
```

### Prompt 2: Từ Vựng HSK 4 Trung Cấp Đầy Đủ
```text
Hãy sử dụng skill tại đường dẫn D:\Dev\NodeJS\alpha-studio\tools\vocabflip\.claude\skills\vocabflip-public-deck-builder để biên soạn bộ thẻ từ vựng "HSK 4 Trung cấp thiết yếu".

Thông tin chi tiết:
- Số lượng thẻ: Khoảng 120 từ vựng trung cấp HSK 4 thường gặp trong các chủ đề đời sống xã hội, học tập và công việc.
- Ngôn ngữ: zh -> vi.
- Category: "hsk_4"
- Tags: ["hsk", "hsk4", "intermediate", "chinese"]
- Deck Name (tiếng Việt): "Từ Vựng HSK 4 Thiết Yếu - Tiếng Trung Trung Cấp"
- Deck Description (tiếng Việt): "Tổng hợp 120 từ vựng và cụm từ HSK 4 quan trọng giúp bạn chinh phục kỳ thi HSK và giao tiếp tự tin hơn."

Yêu cầu kỹ thuật & chất lượng (KHÔNG TẠO PHẦN NOTES):
1. Cấu trúc JSON tuân thủ chính xác định dạng import:
   - "front_fields": ["word", "phonetic"]
   - "back_fields": ["meaning", "example"]
   - "image_display_mode": "none"
   - "image_path": để trống/null
2. Mỗi card cần có (Tuyệt đối không tạo trường "notes"):
   - "front": Chữ Hán giản thể.
   - "front_phonetic": Phiên âm Pinyin đầy đủ dấu thanh.
   - "back": Nghĩa tiếng Việt tự nhiên theo đúng ngữ cảnh trung cấp kèm từ loại/ghi chú nhỏ trong nghĩa (ví dụ: "kiên trì (v) - tiếp tục nỗ lực không ngừng").
   - "examples": 1 câu ví dụ tiếng Trung tự nhiên phù hợp với trình độ HSK 4.
3. Kiểm tra kỹ đa âm tự (多音字) để đảm bảo Pinyin khớp chính xác với nghĩa của từ trong câu.
4. Gợi ý từ khóa tìm kiếm ảnh bìa chất lượng cao.
5. Lưu file JSON vào thư mục: D:\Dev\NodeJS\alpha-studio\tools\vocabflip\.claude\skills\vocabflip-public-deck-builder\tmp\hsk4_intermediate.json
```

### Prompt 3: Lượng Từ Tiếng Trung Thông Dụng (Chinese Measure Words)
```text
Hãy sử dụng skill tại đường dẫn D:\Dev\NodeJS\alpha-studio\tools\vocabflip\.claude\skills\vocabflip-public-deck-builder để thiết kế bộ thẻ từ vựng chuyên đề "Lượng từ tiếng Trung thông dụng".

Thông tin chi tiết:
- Số lượng thẻ: Khoảng 60 lượng từ phổ biến nhất trong tiếng Trung (dùng cho người, con vật, đồ vật, sự việc).
- Ngôn ngữ: zh -> vi.
- Category: "daily"
- Tags: ["grammar", "measure-words", "chinese", "daily"]
- Deck Name (tiếng Việt): "Lượng Từ Tiếng Trung Thông Dụng"
- Deck Description (tiếng Việt): "Làm chủ cách sử dụng 60 lượng từ tiếng Trung phổ biến nhất thông qua các ví dụ ghép danh từ cụ thể."

Yêu cầu kỹ thuật & chất lượng (KHÔNG TẠO PHẦN NOTES):
1. Cấu trúc JSON tuân thủ chính xác định dạng import:
   - "front_fields": ["word", "phonetic"]
   - "back_fields": ["meaning", "example"]
   - "image_display_mode": "none"
   - "image_path": để trống/null
2. Mỗi card cần có (Tuyệt đối không tạo trường "notes"):
   - "front": Lượng từ Hán giản thể (ví dụ: 个, 只, 条, 张).
   - "front_phonetic": Phiên âm Pinyin kèm dấu thanh.
   - "back": Nghĩa tiếng Việt kèm hướng dẫn nhanh (ví dụ: "cái/chiếc - lượng từ chung cho người/đồ vật", hoặc "con (chỉ động vật), bức/tờ (chỉ vật dẹt như giấy, bàn)").
   - "examples": 1 cụm danh từ hoặc câu ví dụ ngắn thể hiện sự kết hợp (ví dụ: 一只猫 [yī zhī māo - một con mèo], 一张桌子 [yī zhāng zhuōzi - một cái bàn]).
3. Gợi ý từ khóa tìm kiếm ảnh bìa sáng tạo biểu thị số lượng hoặc hình ảnh đồ vật.
4. Lưu file JSON vào thư mục: D:\Dev\NodeJS\alpha-studio\tools\vocabflip\.claude\skills\vocabflip-public-deck-builder\tmp\chinese_measure_words.json
```

### Prompt 4: Tiếng Trung Du Lịch & Mua Sắm Thực Tế
```text
Hãy sử dụng skill tại đường dẫn D:\Dev\NodeJS\alpha-studio\tools\vocabflip\.claude\skills\vocabflip-public-deck-builder để thiết kế bộ thẻ "Tiếng Trung Giao Tiếp Du Lịch & Mua Sắm".

Thông tin chi tiết:
- Số lượng thẻ: Khoảng 80 câu giao tiếp và cụm từ thông dụng nhất cho khách du lịch tại Trung Quốc (mua sắm mặc cả, hỏi đường, đặt phòng, gọi món, đi taxi).
- Ngôn ngữ: zh -> vi.
- Category: "travel"
- Tags: ["travel", "chinese", "shopping", "conversation"]
- Deck Name (tiếng Việt): "Tiếng Trung Du Lịch & Mua Sắm Thực Tế"
- Deck Description (tiếng Việt): "80 mẫu câu bỏ túi giúp bạn tự tin du lịch, mua sắm và mặc cả bằng tiếng Trung như người bản xứ."

Yêu cầu kỹ thuật & chất lượng (KHÔNG TẠO PHẦN NOTES):
1. Cấu trúc JSON tuân thủ chính xác định dạng import:
   - "front_fields": ["word", "phonetic"]
   - "back_fields": ["meaning", "example"]
   - "image_display_mode": "none"
   - "image_path": để trống/null
2. Mỗi card cần có (Tuyệt đối không tạo trường "notes"):
   - "front": Câu giao tiếp tiếng Trung giản thể.
   - "front_phonetic": Phiên âm Pinyin toàn bộ câu giúp người dùng luyện phát âm chuẩn.
   - "back": Dịch nghĩa tiếng Việt tự nhiên, phù hợp bối cảnh kèm mẹo nhỏ nếu cần (ví dụ: "Bao nhiêu tiền? [Duōshǎo qián?] - hỏi giá cả").
   - "examples": Đoạn phản hồi hoặc câu đối đáp ngắn liên quan.
3. Gợi ý từ khóa tìm kiếm ảnh bìa phong cảnh Trung Quốc cổ kính kết hợp hiện đại.
4. Lưu file JSON vào thư mục: D:\Dev\NodeJS\alpha-studio\tools\vocabflip\.claude\skills\vocabflip-public-deck-builder\tmp\travel_chinese_shopping.json
```

### Prompt 5: Tiếng Trung Thương Mại & Giao Tiếp Công Sở
```text
Hãy sử dụng skill tại đường dẫn D:\Dev\NodeJS\alpha-studio\tools\vocabflip\.claude\skills\vocabflip-public-deck-builder để xây dựng bộ thẻ chuyên sâu "Tiếng Trung Thương Mại & Công Sở".

Thông tin chi tiết:
- Số lượng thẻ: Khoảng 80 từ vựng và mẫu câu phục vụ cho môi trường làm việc, trao đổi email, họp hành, đàm phán hợp đồng.
- Ngôn ngữ: zh -> vi.
- Category: "business"
- Tags: ["business", "office", "chinese", "commerce"]
- Deck Name (tiếng Việt): "Tiếng Trung Thương Mại & Giao Tiếp Công Sở"
- Deck Description (tiếng Việt): "Trang bị vốn từ vựng và mẫu câu chuyên nghiệp trong giao dịch thương mại, họp hành và làm việc với đối tác Trung Quốc."

Yêu cầu kỹ thuật & chất lượng (KHÔNG TẠO PHẦN NOTES):
1. Cấu trúc JSON tuân thủ chính xác định dạng import:
   - "front_fields": ["word", "phonetic"]
   - "back_fields": ["meaning", "example"]
   - "image_display_mode": "none"
   - "image_path": để trống/null
2. Mỗi card cần có (Tuyệt đối không tạo trường "notes"):
   - "front": Từ vựng/mẫu câu chữ Hán giản thể.
   - "front_phonetic": Phiên âm Pinyin kèm thanh điệu chuẩn.
   - "back": Nghĩa tiếng Việt chuẩn thuật ngữ thương mại/văn phòng.
   - "examples": 1 câu ví dụ thực tế trong công việc (ví dụ: báo giá, hẹn lịch họp, phản hồi khách hàng) kèm pinyin và nghĩa dịch trực tiếp.
3. Đảm bảo dịch nghĩa chuẩn ngôn ngữ kinh doanh Việt Nam, không dịch thô word-by-word.
4. Gợi ý từ khóa tìm kiếm ảnh bìa chủ đề đàm phán, bắt tay doanh nghiệp.
5. Lưu file JSON vào thư mục: D:\Dev\NodeJS\alpha-studio\tools\vocabflip\.claude\skills\vocabflip-public-deck-builder\tmp\business_chinese_office.json
```
