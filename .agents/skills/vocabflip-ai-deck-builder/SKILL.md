---
name: vocabflip-ai-deck-builder
description: Tự động hóa toàn trình việc tạo và xuất bản các bộ thẻ từ vựng (public decks) cho VocabFlip. Tích hợp kiểm tra chống trùng lặp thông minh qua registry (tên deck, chủ đề và kho từ vựng), tự động sinh ảnh bìa chuyên nghiệp bằng AI (generate_image), xây dựng nội dung thẻ chuẩn xác (IPA/Kana/Pinyin, nghĩa tiếng Việt tự nhiên, câu ví dụ thực tế) và tự động đăng tải lên Public Library qua upload_deck.py.
---

# VocabFlip AI Deck Builder

Thư mục chính của skill và các script/reference được đặt tại:
`D:\Dev\NodeJS\alpha-studio\tools\vocabflip\.claude\skills\vocabflip-ai-deck-builder`

Xem tài liệu đầy đủ tại:
[SKILL.md](file:///D:/Dev/NodeJS/alpha-studio/tools/vocabflip/.claude/skills/vocabflip-ai-deck-builder/SKILL.md)

## Các Lệnh Nhanh (Quick Commands)

1. **Kiểm tra trùng chủ đề / tên deck:**
   ```bash
   rtk D:\Dev\conda-envs\py312\python.exe .claude/skills/vocabflip-ai-deck-builder/scripts/manage_registry.py --check-topic "<tên_chủ_đề>"
   ```

2. **Kiểm tra trùng lặp từ vựng:**
   ```bash
   rtk D:\Dev\conda-envs\py312\python.exe .claude/skills/vocabflip-ai-deck-builder/scripts/manage_registry.py --check-words --lang <en|ja|zh|vi> --words "từ1, từ2, từ3"
   ```

3. **Tạo ảnh bìa AI:**
   - Sử dụng tool `generate_image` với tỷ lệ `1:1`, phong cách Flat modern vector illustration, không có chữ.
   - Lưu vào: `.claude/skills/vocabflip-ai-deck-builder/tmp/covers/<slug>.png`.

4. **Xuất bản Deck lên Public Library:**
   ```bash
   rtk D:\Dev\conda-envs\py312\python.exe tools/upload_deck.py -d .claude/skills/vocabflip-ai-deck-builder/tmp/<slug>.json
   ```

5. **Đăng ký deck vào Registry chống trùng lặp:**
   ```bash
   rtk D:\Dev\conda-envs\py312\python.exe .claude/skills/vocabflip-ai-deck-builder/scripts/manage_registry.py --register -d <file_deck_json> --image-prompt "<prompt>"
   ```
