#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
publish_all_exam_decks.py - Tự động xuất bản 8 bộ thẻ luyện thi lên Public Library
và đăng ký thông tin vào Deck Registry.
"""

import os
import sys
import re
import json
import shutil
import subprocess

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
SKILL_ROOT = os.path.abspath(os.path.join(SCRIPT_DIR, ".."))
sys.path.insert(0, SCRIPT_DIR)
from manage_registry import load_registry, save_registry, update_markdown_catalog

PROJECT_ROOT = os.path.abspath(os.path.join(SKILL_ROOT, "..", "..", ".."))
UPLOAD_SCRIPT = os.path.join(PROJECT_ROOT, "tools", "upload_deck.py")
PYTHON_EXE = sys.executable

TMP_DIR = os.path.join(SKILL_ROOT, "tmp")

DECK_CONFIGS = [
    {
        "file": os.path.join(TMP_DIR, "ielts_academic_environment.json"),
        "subtopics": ["Đa dạng sinh học & Sinh thái", "Ô nhiễm & Biến đổi khí hậu", "Năng lượng & Công nghệ sinh học", "Nghiên cứu & Thích nghi"],
        "image_prompt": "Flat modern vector illustration representing academic science and environmental studies, laboratory glassware, green sprout, solar panels, DNA helix, charts, cyan and emerald green palette, 1:1"
    },
    {
        "file": os.path.join(TMP_DIR, "toeic_750_finance.json"),
        "subtopics": ["Tài chính doanh nghiệp & Ngân sách", "Sáp nhập & Thâu tóm", "Kế toán & Kiểm toán", "Đàm phán & Hợp đồng"],
        "image_prompt": "Flat modern vector illustration representing corporate finance, business management, leather briefcase, stock chart, gold coin stack, corporate skyscrapers, navy blue and gold, 1:1"
    },
    {
        "file": os.path.join(TMP_DIR, "jlpt_n2_core.json"),
        "subtopics": ["Nắm bắt & Xem xét tình hình", "Kinh tế & Xã hội nâng cao", "Động từ trừu tượng", "Tính từ N2 diễn đạt sắc thái"],
        "image_prompt": "Flat modern vector illustration of Japanese culture and study, Mount Fuji, cherry blossoms, torii gate, origami crane, indigo blue and crimson red, 1:1"
    },
    {
        "file": os.path.join(TMP_DIR, "jlpt_n4_essential.json"),
        "subtopics": ["Giao tiếp & Thủ tục đời sống", "Nhà cửa & Sinh hoạt thường nhật", "Phương tiện & Đi lại", "Tính từ miêu tả cơ bản"],
        "image_prompt": "Flat modern vector illustration of Japanese everyday study, vocabulary notebook, matcha tea, suburban street view with shinkansen, warm coral and mint green, 1:1"
    },
    {
        "file": os.path.join(TMP_DIR, "hsk3_standard_core.json"),
        "subtopics": ["Giao tiếp hàng ngày & Ý định", "Học tập & Kỳ thi", "Môi trường & Đời sống xã hội", "Kỹ năng giải quyết vấn đề"],
        "image_prompt": "Flat modern vector illustration representing Chinese language learning and culture, Great Wall, red paper lantern, plum blossom branch, imperial red and amber, 1:1"
    },
    {
        "file": os.path.join(TMP_DIR, "hsk5_high_score.json"),
        "subtopics": ["Xu thế kinh tế & Đổi mới sáng tạo", "Cơ cấu xã hội & An sinh", "Chiến lược & Quản lý vĩ mô", "Tư duy biện luận & Bản chất"],
        "image_prompt": "Flat modern vector illustration of contemporary China economy, futuristic skyline, high-speed rail, digital circuit lines, jade green and deep teal, 1:1"
    },
    {
        "file": os.path.join(TMP_DIR, "vpe_beginner_a1a2.json"),
        "subtopics": ["Chào hỏi & Giới thiệu bản thân", "Địa điểm & Giao thông", "Mua sắm & Đồ ăn", "Thời gian & Lịch trình"],
        "image_prompt": "Flat modern vector illustration representing Vietnamese culture, conical hat non la, blooming lotus flower, bamboo stalks, warm sunset amber and green, 1:1"
    },
    {
        "file": os.path.join(TMP_DIR, "vpe_intermediate_b1b2.json"),
        "subtopics": ["Bản sắc văn hóa & Di sản", "Môi trường & Phát triển bền vững", "Kinh tế & Hội nhập quốc tế", "Tranh biện & Nghiên cứu xã hội"],
        "image_prompt": "Flat modern vector illustration of Vietnamese scholarly heritage, Van Mieu Quoc Tu Giam gate, stone turtle stele, parchment scroll, royal blue and gold, 1:1"
    }
]

def publish_all():
    registry = load_registry()
    published_summary = []

    for cfg in DECK_CONFIGS:
        json_path = cfg["file"]
        if not os.path.exists(json_path):
            print(f"[!] Không tìm thấy file: {json_path}")
            continue

        # Đọc dữ liệu trước khi upload (vì upload_deck.py tự động xóa file sau khi upload thành công)
        with open(json_path, "r", encoding="utf-8") as fp:
            data = json.load(fp)
            deck = data["decks"][0]

        deck_name = deck["name"]
        source_lang = deck["source_language"]
        target_lang = deck["target_language"]
        category = deck["category"]
        tags = deck["tags"]
        cards = deck["cards"]
        card_words = [c["front"] for c in cards]

        print(f"\n=======================================================")
        print(f"[*] Đang xuất bản: {deck_name} ({len(cards)} thẻ, {source_lang} -> {target_lang})")
        print(f"=======================================================")

        # Chạy upload_deck.py
        cmd = [PYTHON_EXE, UPLOAD_SCRIPT, "-d", json_path]
        proc = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", cwd=PROJECT_ROOT)
        out = proc.stdout + proc.stderr
        print(out)

        # Trích xuất Public ID và Cloudinary URL từ output
        pub_id_m = re.search(r"ID công khai:\s*([A-Z0-9]+)", out)
        cloud_url_m = re.search(r"URL:\s*(https://res\.cloudinary\.com/[^\s]+)", out)

        public_id = pub_id_m.group(1) if pub_id_m else f"EXAM_{source_lang.upper()}_{len(cards)}"
        cloud_url = cloud_url_m.group(1) if cloud_url_m else None

        deck_entry = {
            "id": public_id,
            "short_id": public_id,
            "name": deck_name,
            "description": deck.get("description", ""),
            "source_language": source_lang,
            "target_language": target_lang,
            "category": category,
            "tags": tags,
            "card_count": len(cards),
            "created_at": "2026-09-19T19:45:00",
            "image_url": cloud_url,
            "cover_image_prompt": cfg.get("image_prompt"),
            "subtopics": cfg.get("subtopics", []),
            "cards_sample": card_words
        }

        # Lưu vào registry
        # Xóa deck cũ nếu trùng tên
        registry["decks"] = [d for d in registry.get("decks", []) if d.get("name") != deck_name]
        registry["decks"].append(deck_entry)

        # Cập nhật index từ vựng
        if "vocabulary_index" not in registry:
            registry["vocabulary_index"] = {"en": {}, "ja": {}, "zh": {}, "vi": {}}
        if source_lang not in registry["vocabulary_index"]:
            registry["vocabulary_index"][source_lang] = {}

        lang_idx = registry["vocabulary_index"][source_lang]
        for w in card_words:
            w_clean = w.strip()
            if w_clean not in lang_idx:
                lang_idx[w_clean] = []
            if deck_name not in lang_idx[w_clean]:
                lang_idx[w_clean].append(deck_name)

        save_registry(registry)
        update_markdown_catalog(registry)

        published_summary.append({
            "name": deck_name,
            "id": public_id,
            "lang": f"{source_lang} -> {target_lang}",
            "category": category,
            "count": len(cards),
            "image_url": cloud_url
        })

    print("\n\n=======================================================")
    print("        TỔNG KẾT XUẤT BẢN 8 BỘ THẺ LUYỆN THI           ")
    print("=======================================================")
    for item in published_summary:
        print(f"- [{item['id']}] {item['name']} ({item['lang']}, {item['count']} thẻ, cat: {item['category']})")
        print(f"  Cover: {item['image_url']}")
    print("=======================================================\n")

if __name__ == "__main__":
    publish_all()
