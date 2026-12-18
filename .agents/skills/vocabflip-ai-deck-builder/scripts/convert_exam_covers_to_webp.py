#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
convert_exam_covers_to_webp.py - Chuyển đổi toàn bộ 8 ảnh bìa sang WebP chất lượng cao
(512x512), tải lên Cloudinary dưới dạng .webp và đồng bộ vào Deck Registry.
"""

import os
import sys
import json
import requests
from PIL import Image

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
SKILL_ROOT = os.path.abspath(os.path.join(SCRIPT_DIR, ".."))
PROJECT_ROOT = os.path.abspath(os.path.join(SKILL_ROOT, "..", "..", ".."))

sys.path.insert(0, SCRIPT_DIR)
from manage_registry import load_registry, save_registry, update_markdown_catalog

COVERS_DIR = os.path.join(SKILL_ROOT, "tmp", "covers")
TOOLS_DIR = os.path.join(PROJECT_ROOT, "tools")
sys.path.insert(0, TOOLS_DIR)
from upload_deck import load_env, upload_image_to_cloudinary, process_and_convert_to_webp

EXAM_DECKS = [
    ("Từ Vựng IELTS Academic Band 7.0+ - Môi Trường & Khoa Học", "ielts_academic_environment.jpg"),
    ("Từ Vựng TOEIC Mục Tiêu 750+ - Quản Trị & Tài Chính", "toeic_750_finance.jpg"),
    ("Từ Vựng JLPT N2 Thiết Yếu - Động Từ & Danh Từ Nâng Cao", "jlpt_n2_core.jpg"),
    ("Từ Vựng JLPT N4 Trọng Tâm - Đời Sống & Giao Tiếp", "jlpt_n4_essential.jpg"),
    ("Từ Vựng HSK 3 Chuẩn - Giao Tiếp & Luyện Thi HSKK", "hsk3_standard_core.jpg"),
    ("Từ Vựng HSK 5 Chinh Phục Điểm Cao - Xã Hội & Kinh Tế", "hsk5_high_score.jpg"),
    ("Từ Vựng Ôn Thi Năng Lực Tiếng Việt Sơ Cấp (Bậc 1-2)", "vpe_beginner_a1a2.jpg"),
    ("Từ Vựng Ôn Thi Năng Lực Tiếng Việt Trung Cấp (Bậc 3-4)", "vpe_intermediate_b1b2.jpg"),
]

def main():
    env = load_env()
    registry = load_registry()
    updated_count = 0

    print("=======================================================")
    print("[*] BẮT ĐẦU CHUYỂN ĐỔI 8 ẢNH BÌA SANG WEBP VÀ UPLOAD CLOUDINARY")
    print("=======================================================")

    for deck_name, img_name in EXAM_DECKS:
        img_path = os.path.join(COVERS_DIR, img_name)
        if not os.path.exists(img_path):
            print(f"[!] Không tìm thấy file: {img_path}")
            continue

        print(f"\n[*] Đang xử lý: {deck_name}")
        webp_path = process_and_convert_to_webp(img_path, max_width=512, quality=82)
        
        # Upload WebP lên Cloudinary
        cloud_url = upload_image_to_cloudinary(webp_path, env)
        if cloud_url:
            print(f"[+] Cloudinary WebP URL: {cloud_url}")
            # Cập nhật vào registry
            for d in registry.get("decks", []):
                if d.get("name") == deck_name:
                    d["image_url"] = cloud_url
                    updated_count += 1
                    break

    save_registry(registry)
    update_markdown_catalog(registry)
    print("\n=======================================================")
    print(f"[🎉 HOÀN TẤT] Đã chuyển đổi và cập nhật {updated_count}/8 bộ thẻ sang ảnh WebP!")
    print("=======================================================")

if __name__ == "__main__":
    main()
