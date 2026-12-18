#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
seed_history.py - Nạp dữ liệu các bộ thẻ đã có trong tmp vào deck-registry.json
"""

import os
import sys
import glob
import json

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
SKILL_ROOT = os.path.abspath(os.path.join(SCRIPT_DIR, ".."))
sys.path.insert(0, SCRIPT_DIR)
from manage_registry import load_registry, save_registry, update_markdown_catalog

PUBLIC_TMP = os.path.abspath(os.path.join(SKILL_ROOT, "..", "vocabflip-public-deck-builder", "tmp"))

def seed():
    registry = load_registry()
    json_files = glob.glob(os.path.join(PUBLIC_TMP, "*.json"))
    print(f"[*] Tìm thấy {len(json_files)} file JSON trong {PUBLIC_TMP}")

    for jf in json_files:
        try:
            with open(jf, "r", encoding="utf-8") as fp:
                data = json.load(fp)
            
            if "decks" in data and isinstance(data["decks"], list) and len(data["decks"]) > 0:
                deck = data["decks"][0]
            elif "name" in data and "cards" in data:
                deck = data
            else:
                continue

            name = deck.get("name", "").strip()
            if not name:
                continue

            # Check if exists
            exists = any(d.get("name", "").strip().lower() == name.lower() for d in registry.get("decks", []))
            if exists:
                continue

            cards = deck.get("cards", [])
            source_lang = deck.get("source_language", "en").strip().lower()
            target_lang = deck.get("target_language", "vi").strip().lower()
            category = deck.get("category", "other")
            tags = deck.get("tags", [])
            desc = deck.get("description", "")
            
            front_words = [c.get("front", "").strip() for c in cards if c.get("front")]

            deck_entry = {
                "id": deck.get("id") or deck.get("short_id") or os.path.splitext(os.path.basename(jf))[0],
                "name": name,
                "description": desc,
                "source_language": source_lang,
                "target_language": target_lang,
                "category": category,
                "tags": tags,
                "card_count": len(cards),
                "created_at": "2026-06-14T00:00:00",
                "image_path": deck.get("image_path"),
                "cards_sample": front_words
            }
            registry["decks"].append(deck_entry)

            # index words
            if "vocabulary_index" not in registry:
                registry["vocabulary_index"] = {"en": {}, "ja": {}, "zh": {}, "vi": {}}
            if source_lang not in registry["vocabulary_index"]:
                registry["vocabulary_index"][source_lang] = {}

            lang_index = registry["vocabulary_index"][source_lang]
            for w in front_words:
                w_clean = w.strip()
                if w_clean not in lang_index:
                    lang_index[w_clean] = []
                if name not in lang_index[w_clean]:
                    lang_index[w_clean].append(name)

            print(f"  [+] Đã nạp: '{name}' ({len(cards)} thẻ, {source_lang} -> {target_lang})")
        except Exception as e:
            print(f"  [!] Lỗi khi nạp {jf}: {e}")

    # Add the 2 published decks from earlier session if not present
    pub_decks = [
        {
            "id": "020F5808",
            "name": "Từ Vựng Tiếng Anh Du Lịch Bỏ Túi",
            "description": "Tổng hợp 60 từ vựng và cụm từ tiếng Anh thực tế thiết yếu cho các chuyến du lịch nước ngoài.",
            "source_language": "en",
            "target_language": "vi",
            "category": "travel",
            "tags": ["travel", "english", "survival", "a2"],
            "card_count": 60,
            "created_at": "2026-09-19T19:02:00",
            "image_url": "https://res.cloudinary.com/dkkwty0qr/image/upload/v1789819368/vocabflip/deck_covers/ufryikbpydlgm2hzv5ds.jpg",
            "subtopics": ["Sân bay & Thủ tục bay", "Khách sạn & Lưu trú", "Đi lại & Giao thông", "Ăn uống & Khẩn cấp"],
            "cards_sample": ["boarding pass", "baggage claim", "departure", "customs", "boarding gate", "carry-on", "transit", "reservation", "front desk", "wake-up call"]
        },
        {
            "id": "09248963",
            "name": "Từ Vựng TOEIC Cốt Lõi - Văn Phòng & Công Sở",
            "description": "Bộ từ vựng trọng tâm thường gặp trong đề thi TOEIC chủ đề môi trường công sở, giao tiếp văn phòng và điều hành doanh nghiệp.",
            "source_language": "en",
            "target_language": "vi",
            "category": "toeic",
            "tags": ["toeic", "business", "office", "workplace"],
            "card_count": 60,
            "created_at": "2026-09-19T19:03:00",
            "image_url": "https://res.cloudinary.com/dj1zc1fsv/image/upload/v1789819397/vocabflip/deck_covers/wxgp8eeueamwnts1oogc.jpg",
            "subtopics": ["Họp hành & Giao tiếp", "Nhân sự & Tuyển dụng", "Tài chính & Ngân sách", "Hợp đồng & Đàm phán"],
            "cards_sample": ["agenda", "schedule", "brainstorm", "minutes", "chairperson", "postpone", "unanimous", "candidate", "resume", "applicant"]
        }
    ]
    for pd in pub_decks:
        if not any(d.get("name", "").strip().lower() == pd["name"].lower() for d in registry.get("decks", [])):
            registry["decks"].append(pd)
            print(f"  [+] Đã thêm bộ thẻ đã xuất bản: {pd['name']}")

    save_registry(registry)
    update_markdown_catalog(registry)
    print(f"\n[🎉] Seed hoàn tất! Tổng cộng {len(registry['decks'])} decks trong registry.")

if __name__ == "__main__":
    seed()
