#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
publish_20_new_decks.py - Kiểm tra trùng lặp chéo (Cross-batch Audit),
gắn ảnh bìa AI, tự động xuất bản 20 bộ thẻ mới lên Public Library
và cập nhật vào Deck Registry (deck-registry.json & deck-registry.md).
"""

import os
import sys
import re
import json
import shutil
import subprocess
from datetime import datetime

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
SKILL_ROOT = os.path.abspath(os.path.join(SCRIPT_DIR, ".."))
PROJECT_ROOT = os.path.abspath(os.path.join(SKILL_ROOT, "..", "..", ".."))
sys.path.insert(0, SCRIPT_DIR)
sys.path.insert(0, os.path.join(PROJECT_ROOT, "tools"))

from manage_registry import load_registry, save_registry, update_markdown_catalog
from upload_deck import process_and_convert_to_webp

UPLOAD_SCRIPT = os.path.join(PROJECT_ROOT, "tools", "upload_deck.py")
PYTHON_EXE = sys.executable
TMP_DIR = os.path.join(SKILL_ROOT, "tmp")
COVERS_DIR = os.path.join(TMP_DIR, "covers")

DECKS_MANIFEST = [
    ("deck_01_toefl_ibt.json", "toefl_ibt_campus_science", "Flat modern vector illustration representing university campus life and social sciences, classic ivy university lecture hall, archaeology magnifying glass, fossil shell, globe, and telescope, warm collegiate navy blue, amber, and cream palette, 1:1"),
    ("deck_02_ielts_tech_urban.json", "ielts_tech_ai_urban", "Flat modern vector illustration of futuristic smart city and artificial intelligence, glowing neural network brain icon above sleek sustainable skyscrapers, autonomous electric monorail, cyber shield symbol, electric cyan, violet, and dark slate palette, 1:1"),
    ("deck_03_ielts_health_psych.json", "ielts_health_psychology", "Flat modern vector illustration representing medical science, mental health, and public wellness, stethoscope, serene human head profile with blooming botanical leaves inside, heart pulse wave, DNA strand, soothing teal, coral pink, and mint green palette, 1:1"),
    ("deck_04_sat_verbal.json", "digital_sat_verbal", "Flat modern vector illustration representing classical rhetoric, literature, and critical reading, antique fountain pen, open hardcover book with glowing geometric light beams, classical Greek column, owl symbol of wisdom, deep burgundy, gold, and ivory palette, 1:1"),
    ("deck_05_thpt_phrasal_collocations.json", "thpt_qg_phrasal_collocations", "Flat modern vector illustration representing high school graduation exam success and dynamic language connections, graduation cap, interconnected colorful puzzle nodes, trophy star, soaring paper airplane, energetic royal blue, bright orange, and yellow palette, 1:1"),
    ("deck_06_toeic_supply_chain.json", "toeic_supply_chain_logistics", "Flat modern vector illustration of global supply chain, import-export logistics, and manufacturing, cargo container ship, freight airplane, automated warehouse robotic arm, shipping boxes and globe, industrial ocean blue, orange, and steel grey palette, 1:1"),
    ("deck_07_english_it_software.json", "english_it_software_engineering", "Flat modern vector illustration representing software engineering, cloud computing, and Agile development, sleek laptop with abstract code blocks, cloud server nodes, infinity DevOps loop, git branch tree icon, dark mode indigo, neon emerald, and sky blue palette, 1:1"),
    ("deck_08_english_idioms_slang.json", "english_idioms_modern_slang", "Flat modern vector illustration of expressive modern conversation, idioms, and pop culture slang, colorful overlapping speech bubbles with lightning bolt, teacup spilling sparkles, cool sunglasses, headphones, vibrant magenta, purple, and sunny yellow palette, 1:1"),
    ("deck_09_jlpt_n5_foundation.json", "jlpt_n5_foundation", "Flat modern vector illustration for beginner Japanese learning, cute Daruma doll, blooming pink sakura cherry blossoms, traditional school backpack randoseru, Mount Fuji silhouette in morning sun, soft pastel pink, sky blue, and cream palette, 1:1"),
    ("deck_10_jlpt_n1_advanced.json", "jlpt_n1_advanced_press", "Flat modern vector illustration representing advanced Japanese mastery, Tokyo skyline with Tokyo Tower at twilight, traditional calligraphy brush creating a dynamic zen circle Enso, justice scales and fountain pen, dramatic crimson red, charcoal black, and gold palette, 1:1"),
    ("deck_11_bjt_keigo_business.json", "bjt_business_keigo", "Flat modern vector illustration representing Japanese corporate business etiquette and Keigo, two business professionals exchanging business cards meishi with a polite bow against modern Tokyo office glass buildings, navy blue, slate grey, and warm sakura accent palette, 1:1"),
    ("deck_12_it_passport_brse.json", "japanese_it_passport_brse", "Flat modern vector illustration of a Bridge Software Engineer connecting Japan and technology, futuristic suspension bridge made of digital circuit lines linking Mount Fuji and modern server towers, microchip and gear icons, cyber teal, deep indigo, and coral red palette, 1:1"),
    ("deck_13_tokutei_ginou_food.json", "tokutei_ginou_food_service", "Flat modern vector illustration of Japanese culinary arts and food hygiene service, traditional wooden ramen bowl, sushi nigiri on wooden board, sparkling clean chef hat, Japanese noren curtain, warm appetizing vermilion orange, wood brown, and fresh green palette, 1:1"),
    ("deck_14_hsk2_standard.json", "hsk2_standard_elementary", "Flat modern vector illustration for elementary Chinese learning, cheerful giant panda holding bamboo beside a traditional Chinese pavilion, glowing paper lanterns, bicycle on a park path, warm jade green, vermilion red, and soft gold palette, 1:1"),
    ("deck_15_hsk6_mastery.json", "hsk6_mastery_chengyu", "Flat modern vector illustration representing classical Chinese philosophy and literary mastery, majestic misty karst mountains, traditional bamboo scroll, inkstone with calligraphy brush, soaring golden phoenix silhouette, imperial gold, deep ink teal, and cinnabar red palette, 1:1"),
    ("deck_16_chinese_ecommerce_taobao.json", "chinese_ecommerce_taobao", "Flat modern vector illustration of Chinese e-commerce, online shopping, and cross-border logistics, smartphone screen with glowing shopping cart, parcel boxes on a high-speed conveyor belt, cargo jet and delivery scooter, energetic tangerine orange, crimson red, and royal blue palette, 1:1"),
    ("deck_17_chinese_chengyu_slang.json", "chinese_chengyu_internet_slang", "Flat modern vector illustration blending traditional Chinese opera mask motifs with modern social media livestream ring light, smartphone floating heart icons, playful trending flame and chat bubbles, neon pink, electric turquoise, and red palette, 1:1"),
    ("deck_18_vstep_advanced_c1c2.json", "vpe_advanced_c1c2", "Flat modern vector illustration of high-level Vietnamese academic, cultural, and legal heritage, ancient bronze Dong Son drum motif, lotus fountain pen, scales of justice, historic Hanoi architecture silhouette, regal bronze gold, deep emerald green, and crimson palette, 1:1"),
    ("deck_19_vietnamese_daily_streetfood.json", "vietnamese_daily_street_food", "Flat modern vector illustration of vibrant Vietnamese street food and daily life, steaming bowl of Pho, crispy Banh Mi sandwich, iced phin drip coffee ca phe sua da, vintage scooter and low plastic stools on a sunny sidewalk, warm saffron yellow, terracotta, and herb green palette, 1:1"),
    ("deck_20_vietnamese_business_ja.json", "vietnamese_business_for_japanese", "Flat modern vector illustration of Vietnam-Japan business investment and industrial partnership, modern high-tech factory and skyscraper skyline with blooming lotus flower and sakura cherry blossom branch, handshake icon and briefcase, professional navy blue, crimson red, and gold palette, 1:1"),
]


BRAIN_DIR = r"C:\Users\XEON\.gemini\antigravity-cli\brain\63643806-224b-479a-af92-35449cb72e07"


def find_cover_file(slug):
    os.makedirs(COVERS_DIR, exist_ok=True)
    for ext in [".webp", ".png", ".jpg", ".jpeg"]:
        p = os.path.join(COVERS_DIR, f"{slug}{ext}")
        if os.path.exists(p):
            return p
    if os.path.exists(BRAIN_DIR):
        matches = [
            os.path.join(BRAIN_DIR, fn)
            for fn in os.listdir(BRAIN_DIR)
            if fn.startswith(slug) and fn.lower().endswith((".jpg", ".jpeg", ".png", ".webp"))
        ]
        if matches:
            matches.sort(key=lambda x: os.path.getmtime(x), reverse=True)
            dst_png = os.path.join(COVERS_DIR, f"{slug}.png")
            shutil.copy2(matches[0], dst_png)
            return dst_png
    return None


def audit_all():
    registry = load_registry()
    seen_by_lang = {}
    for lang, idx_map in registry.get("vocabulary_index", {}).items():
        seen_by_lang[lang] = {w.strip().lower(): list(decks) for w, decks in idx_map.items()}

    all_ok = True
    for json_file, slug, _ in DECKS_MANIFEST:
        cover_path = find_cover_file(slug)
        if not cover_path:
            print(f"[MISSING COVER] {slug}")
            all_ok = False

        path = os.path.join(TMP_DIR, json_file)
        if not os.path.exists(path):
            print(f"[MISSING JSON] {json_file} (Cover: {'OK' if cover_path else 'MISSING'})")
            all_ok = False
            continue

        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
        deck = data["decks"][0]
        name = deck["name"]
        lang = deck["source_language"].strip().lower()
        cards = deck["cards"]

        if lang not in seen_by_lang:
            seen_by_lang[lang] = {}

        dups = []
        for c in cards:
            w = c["front"].strip().lower()
            if w in seen_by_lang[lang]:
                dups.append((c["front"], seen_by_lang[lang][w]))
            else:
                seen_by_lang[lang][w] = [name]

        print(f"[AUDIT] {json_file:<42} | {lang}->{deck['target_language']} | Cards: {len(cards):<3} | Cover: {'OK' if cover_path else 'MISSING'} | Dups: {len(dups)}")
        if dups:
            all_ok = False
            for w, srcs in dups[:10]:
                print(f"   -> DUP: '{w}' in {srcs}")

    return all_ok


def publish_all():
    registry = load_registry()
    published = []

    for json_file, slug, prompt in DECKS_MANIFEST:
        json_path = os.path.join(TMP_DIR, json_file)
        if not os.path.exists(json_path):
            print(f"[!] Bỏ qua vì chưa có file: {json_path}")
            continue

        with open(json_path, "r", encoding="utf-8") as f:
            data = json.load(f)
        deck = data["decks"][0]

        # Kiểm tra nếu deck đã có trong registry và đã có image_url trên Cloudinary thì bỏ qua
        existing_names = {d.get("name"): d for d in registry.get("decks", [])}
        if deck["name"] in existing_names and (existing_names[deck["name"]].get("image_url") or "").startswith("http"):
            print(f"[=] Deck '{deck['name']}' đã được xuất bản trước đó. Bỏ qua.")
            continue

        cover_file = find_cover_file(slug)
        if cover_file:
            # Lưu một bản WebP chuẩn trong tmp/covers/<slug>.webp để lưu trữ
            webp_archive = os.path.join(COVERS_DIR, f"{slug}.webp")
            if os.path.abspath(cover_file) != os.path.abspath(webp_archive):
                tmp_copy = os.path.join(COVERS_DIR, f"_tmp_{slug}{os.path.splitext(cover_file)[1]}")
                shutil.copy2(cover_file, tmp_copy)
                converted = process_and_convert_to_webp(tmp_copy, max_width=512, quality=84)
                if os.path.exists(converted):
                    if os.path.exists(webp_archive):
                        os.remove(webp_archive)
                    os.rename(converted, webp_archive)
                if os.path.exists(cover_file) and cover_file.endswith(".png"):
                    try:
                        os.remove(cover_file)
                    except Exception:
                        pass
            deck["image_path"] = webp_archive
            with open(json_path, "w", encoding="utf-8") as f:
                json.dump(data, f, ensure_ascii=False, indent=2)

        # Tạo bản sao backup JSON trước khi upload_deck.py tự xóa
        backup_json = os.path.join(TMP_DIR, f"_bak_{json_file}")
        shutil.copy2(json_path, backup_json)

        print(f"\n[*] Đang xuất bản: {deck['name']} ({len(deck['cards'])} thẻ)...")
        cmd = [PYTHON_EXE, UPLOAD_SCRIPT, "-d", json_path]
        proc = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", cwd=PROJECT_ROOT)
        out = proc.stdout + proc.stderr
        print(out)

        pub_id_m = re.search(r"ID công khai:\s*([A-Z0-9]+)", out)
        cloud_url_m = re.search(r"URL:\s*(https://res\.cloudinary\.com/[^\s]+)", out)

        if not pub_id_m:
            print(f"[!] Lỗi khi xuất bản {json_file}, khôi phục từ backup.")
            if os.path.exists(backup_json) and not os.path.exists(json_path):
                os.rename(backup_json, json_path)
            continue

        if os.path.exists(backup_json):
            os.remove(backup_json)

        public_id = pub_id_m.group(1)
        cloud_url = cloud_url_m.group(1) if cloud_url_m else None
        card_words = [c["front"].strip() for c in deck["cards"]]
        source_lang = deck["source_language"].strip().lower()

        deck_entry = {
            "id": public_id,
            "short_id": public_id,
            "name": deck["name"],
            "description": deck.get("description", ""),
            "source_language": source_lang,
            "target_language": deck["target_language"].strip().lower(),
            "category": deck.get("category", "other"),
            "tags": deck.get("tags", []),
            "card_count": len(deck["cards"]),
            "created_at": datetime.now().isoformat(),
            "image_url": cloud_url,
            "cover_image_prompt": prompt,
            "subtopics": deck.get("subtopics", []),
            "cards_sample": card_words,
        }

        registry["decks"] = [d for d in registry.get("decks", []) if d.get("name") != deck["name"]]
        registry["decks"].append(deck_entry)

        if "vocabulary_index" not in registry:
            registry["vocabulary_index"] = {"en": {}, "ja": {}, "zh": {}, "vi": {}}
        if source_lang not in registry["vocabulary_index"]:
            registry["vocabulary_index"][source_lang] = {}

        lang_idx = registry["vocabulary_index"][source_lang]
        for w in card_words:
            if w not in lang_idx:
                lang_idx[w] = []
            if deck["name"] not in lang_idx[w]:
                lang_idx[w].append(deck["name"])

        save_registry(registry)
        update_markdown_catalog(registry)
        published.append(deck_entry)

    print(f"\n[🎉 HOÀN TẤT] Đã xuất bản mới {len(published)} bộ thẻ lên Public Library!")


if __name__ == "__main__":
    if "--publish" in sys.argv:
        publish_all()
    else:
        audit_all()
