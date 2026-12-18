# Bộ Prompt Đầy Đủ Tạo Deck Cho Cả 5 File Dữ Liệu Nguồn

Tài liệu này chứa bộ 5 prompts mẫu đầy đủ dùng để yêu cầu AI (sử dụng skill tại `D:\Dev\NodeJS\alpha-studio\tools\vocabflip\.claude\skills\vocabflip-docx-deck-builder`) tự động trích xuất, phân tích và tạo 5 bộ thẻ tổng hợp tương ứng từ các tệp văn bản đã được chuẩn bị sẵn.

Do số lượng từ trong mỗi tệp lớn, các prompt được thiết kế chi tiết để AI hiểu rõ yêu cầu **chia nhỏ xử lý theo đợt (batch) từ 50-80 từ** nhằm chống quá tải token của mô hình, đảm bảo tính toàn vẹn dữ liệu và tạo ra 1 file JSON duy nhất để xuất bản.

---

## Prompt 1: Từ vựng tiếng Nhật JLPT N5 tổng hợp (`n5_source.txt`)

```text
Hãy sử dụng skill tại đường dẫn D:\Dev\NodeJS\alpha-studio\tools\vocabflip\.claude\skills\vocabflip-docx-deck-builder để thiết kế bộ thẻ từ vựng tiếng Nhật N5 tổng hợp từ tài liệu nguồn.

Thông tin chi tiết:
- Tài liệu nguồn: .claude/skills/vocabflip-docx-deck-builder/references/n5_source.txt
- Tên bộ thẻ (Deck Name): "Từ vựng tiếng Nhật JLPT N5 tổng hợp"
- Mô tả bộ thẻ: "Trọn bộ từ vựng tiếng Nhật cấp độ JLPT N5 đầy đủ danh từ, động từ, tính từ, trạng từ được trích xuất từ tài liệu, có kèm chữ Hán, Hiragana đọc phát âm, dịch nghĩa tự nhiên tiếng Việt và câu ví dụ."
- Ngôn ngữ: ja -> vi
- Category: "vocabulary"
- Tags: ["jlpt-n5", "vocabulary", "japanese"]

Yêu cầu thực hiện theo đợt (Batch Processing):
1. Đọc tệp nguồn references/n5_source.txt. Vì tệp này chứa hơn 600 từ, hãy xử lý theo từng đợt (batch) từ 50-80 từ để tránh quá tải token.
2. Với mỗi đợt, trích xuất cấu trúc:
   - "front": Kanji nếu có (ví dụ: "朝"), hoặc Kana nếu từ đó không có Kanji (ví dụ: "あさって", "アパート").
   - "front_phonetic": Cách đọc bằng Hiragana (đối với từ có Kanji).
   - "back": Nghĩa tiếng Việt tự nhiên từ tệp nguồn.
   - "examples": Tự động bổ sung 1 câu ví dụ tiếng Nhật tự nhiên trình độ N5 kèm bản dịch tiếng Việt trực tiếp sau câu ví dụ.
   - "tags": ["jlpt-n5", <từ loại như: noun, verb, adj-i, adj-na, other>]
3. Tích lũy danh sách thẻ qua từng đợt. Sau khi quét hết toàn bộ tệp, hãy hợp nhất tất cả thành một cấu trúc JSON duy nhất.
4. Gợi ý 3 từ khóa tìm kiếm ảnh bìa Nhật Bản chất lượng cao làm cover (kích thước đề xuất 200px width).
5. Lưu file JSON kết quả vào thư mục: .claude/skills/vocabflip-docx-deck-builder/tmp/jlpt_n5_consolidated.json
6. Chạy script upload_deck.py để tải bộ thẻ này lên thư viện công cộng (Public Library).
```

---

## Prompt 2: Từ vựng tiếng Nhật JLPT N4 tổng hợp (`n4_source.txt`)

```text
Hãy sử dụng skill tại đường dẫn D:\Dev\NodeJS\alpha-studio\tools\vocabflip\.claude\skills\vocabflip-docx-deck-builder để thiết kế bộ thẻ từ vựng tiếng Nhật N4 tổng hợp từ tài liệu nguồn.

Thông tin chi tiết:
- Tài liệu nguồn: .claude/skills/vocabflip-docx-deck-builder/references/n4_source.txt
- Tên bộ thẻ (Deck Name): "Từ vựng tiếng Nhật JLPT N4 tổng hợp"
- Mô tả bộ thẻ: "Tổng hợp từ vựng tiếng Nhật trình độ JLPT N4 đầy đủ danh từ, động từ, tính từ, trạng từ... kèm chữ Hán, Hiragana đọc phát âm, giải nghĩa tiếng Việt chuẩn xác và ví dụ minh họa."
- Ngôn ngữ: ja -> vi
- Category: "vocabulary"
- Tags: ["jlpt-n4", "vocabulary", "japanese"]

Yêu cầu thực hiện theo đợt (Batch Processing):
1. Đọc tệp nguồn references/n4_source.txt và xử lý theo từng đợt từ 50-80 từ để tránh lỗi quá tải token của mô hình.
2. Với mỗi đợt, trích xuất cấu trúc:
   - "front": Kanji nếu có, hoặc Kana nếu từ đó không có Kanji.
   - "front_phonetic": Cách đọc bằng Hiragana (đối với từ có Kanji).
   - "back": Nghĩa tiếng Việt tự nhiên từ tệp nguồn.
   - "examples": Bổ sung 1 câu ví dụ tiếng Nhật tự nhiên trình độ N4 kèm bản dịch tiếng Việt trực tiếp sau câu ví dụ.
   - "tags": ["jlpt-n4", <từ loại như: noun, verb, adj-i, adj-na, other>]
3. Sau khi quét hết toàn bộ tệp, hãy hợp nhất danh sách thẻ thành một cấu trúc JSON duy nhất.
4. Gợi ý 3 từ khóa tìm kiếm ảnh bìa Nhật Bản chất lượng làm cover.
5. Lưu file JSON kết quả vào thư mục: .claude/skills/vocabflip-docx-deck-builder/tmp/jlpt_n4_consolidated.json
6. Chạy script upload_deck.py để tải bộ thẻ này lên thư viện công cộng.
```

---

## Prompt 3: Chữ Hán tiếng Nhật JLPT N5 tổng hợp (`kanji_n5_source.txt`)

```text
Hãy sử dụng skill tại đường dẫn D:\Dev\NodeJS\alpha-studio\tools\vocabflip\.claude\skills\vocabflip-docx-deck-builder để thiết kế bộ thẻ chữ Hán N5 tổng hợp từ tài liệu nguồn.

Thông tin chi tiết:
- Tài liệu nguồn: .claude/skills/vocabflip-docx-deck-builder/references/kanji_n5_source.txt
- Tên bộ thẻ (Deck Name): "Chữ Hán tiếng Nhật JLPT N5 tổng hợp"
- Mô tả bộ thẻ: "Tuyển tập chữ Hán cấp độ JLPT N5 căn bản nhất dành cho người mới bắt đầu, kèm âm Onyomi/Kunyomi, âm Hán Việt, nghĩa tiếng Việt và ví dụ từ ghép thực tế."
- Ngôn ngữ: ja -> vi
- Category: "kanji"
- Tags: ["jlpt-n5", "kanji", "japanese"]

Yêu cầu thực hiện theo đợt (Batch Processing):
1. Đọc tệp nguồn references/kanji_n5_source.txt và xử lý theo từng đợt từ 50-80 chữ Hán để tránh lỗi quá tải token của mô hình.
2. Với mỗi đợt, trích xuất cấu trúc:
   - "front": Chữ Hán (Kanji).
   - "front_phonetic": Âm đọc Onyomi và Kunyomi bằng Hiragana/Katakana.
   - "back": Nghĩa tiếng Việt chính xác và âm Hán Việt (nếu có) từ tệp nguồn.
   - "examples": 1 câu ví dụ sử dụng từ ghép có chứa chữ Hán đó trình độ N5 kèm dịch nghĩa tiếng Việt trực tiếp sau câu ví dụ.
   - "tags": ["jlpt-n5", "kanji"]
3. Sau khi quét hết toàn bộ chữ Hán trong tệp, hãy hợp nhất danh sách thẻ thành một cấu trúc JSON duy nhất.
4. Lưu file JSON kết quả vào thư mục: .claude/skills/vocabflip-docx-deck-builder/tmp/jlpt_n5_kanji_consolidated.json
5. Gợi ý 3 từ khóa tìm kiếm ảnh bìa Nhật Bản chất lượng làm cover.
6. Chạy script upload_deck.py để tải bộ thẻ này lên thư viện công cộng.
```

---

## Prompt 4: Chữ Hán tiếng Nhật JLPT N4 tổng hợp (`kanji_n4_source.txt`)

```text
Hãy sử dụng skill tại đường dẫn D:\Dev\NodeJS\alpha-studio\tools\vocabflip\.claude\skills\vocabflip-docx-deck-builder để thiết kế bộ thẻ chữ Hán N4 tổng hợp từ tài liệu nguồn.

Thông tin chi tiết:
- Tài liệu nguồn: .claude/skills/vocabflip-docx-deck-builder/references/kanji_n4_source.txt
- Tên bộ thẻ (Deck Name): "Chữ Hán tiếng Nhật JLPT N4 tổng hợp"
- Mô tả bộ thẻ: "Tổng hợp toàn bộ chữ Hán cấp độ JLPT N4 kèm âm đọc Onyomi/Kunyomi, âm Hán Việt, giải nghĩa chi tiết và câu ví dụ ứng dụng."
- Ngôn ngữ: ja -> vi
- Category: "kanji"
- Tags: ["jlpt-n4", "kanji", "japanese"]

Yêu cầu thực hiện theo đợt (Batch Processing):
1. Đọc tệp nguồn references/kanji_n4_source.txt và xử lý theo từng đợt từ 50-80 chữ Hán để tránh lỗi quá tải token của mô hình.
2. Với mỗi đợt, trích xuất cấu trúc:
   - "front": Chữ Hán (Kanji).
   - "front_phonetic": Âm đọc Onyomi và Kunyomi bằng Hiragana/Katakana.
   - "back": Nghĩa tiếng Việt chính xác và âm Hán Việt (nếu có) từ tệp nguồn.
   - "examples": 1 câu ví dụ sử dụng từ ghép có chứa chữ Hán đó trình độ N4 kèm dịch nghĩa tiếng Việt trực tiếp sau câu ví dụ.
   - "tags": ["jlpt-n4", "kanji"]
3. Sau khi quét hết toàn bộ chữ Hán trong tệp, hãy hợp nhất danh sách thẻ thành một cấu trúc JSON duy nhất.
4. Lưu file JSON kết quả vào thư mục: .claude/skills/vocabflip-docx-deck-builder/tmp/jlpt_n4_kanji_consolidated.json
5. Gợi ý 3 từ khóa tìm kiếm ảnh bìa Nhật Bản chất lượng làm cover.
6. Chạy script upload_deck.py để tải bộ thẻ này lên thư viện công cộng.
```

---

## Prompt 5: Chữ Hán tiếng Nhật JLPT N3 tổng hợp (`kanji_n3_source.txt`)

```text
Hãy sử dụng skill tại đường dẫn D:\Dev\NodeJS\alpha-studio\tools\vocabflip\.claude\skills\vocabflip-docx-deck-builder để thiết kế bộ thẻ chữ Hán N3 tổng hợp từ tài liệu nguồn.

Thông tin chi tiết:
- Tài liệu nguồn: .claude/skills/vocabflip-docx-deck-builder/references/kanji_n3_source.txt
- Tên bộ thẻ (Deck Name): "Chữ Hán tiếng Nhật JLPT N3 tổng hợp"
- Mô tả bộ thẻ: "Tổng hợp toàn bộ chữ Hán trung cấp cấp độ JLPT N3 kèm âm đọc Onyomi/Kunyomi, âm Hán Việt, giải nghĩa chi tiết và câu ví dụ ứng dụng."
- Ngôn ngữ: ja -> vi
- Category: "kanji"
- Tags: ["jlpt-n3", "kanji", "japanese"]

Yêu cầu thực hiện theo đợt (Batch Processing):
1. Đọc tệp nguồn references/kanji_n3_source.txt và xử lý theo từng đợt từ 50-80 chữ Hán để tránh lỗi quá tải token của mô hình.
2. Với mỗi đợt, trích xuất cấu trúc:
   - "front": Chữ Hán (Kanji).
   - "front_phonetic": Âm đọc Onyomi và Kunyomi bằng Hiragana/Katakana.
   - "back": Nghĩa tiếng Việt chính xác và âm Hán Việt (nếu có) từ tệp nguồn.
   - "examples": 1 câu ví dụ sử dụng từ ghép có chứa chữ Hán đó trình độ N3 kèm dịch nghĩa tiếng Việt trực tiếp sau câu ví dụ.
   - "tags": ["jlpt-n3", "kanji"]
3. Sau khi quét hết toàn bộ chữ Hán trong tệp, hãy hợp nhất danh sách thẻ thành một cấu trúc JSON duy nhất.
4. Lưu file JSON kết quả vào thư mục: .claude/skills/vocabflip-docx-deck-builder/tmp/jlpt_n3_kanji_consolidated.json
5. Gợi ý 3 từ khóa tìm kiếm ảnh bìa Nhật Bản chất lượng làm cover.
6. Chạy script upload_deck.py để tải bộ thẻ này lên thư viện công cộng.
```
