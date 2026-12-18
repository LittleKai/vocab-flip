#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
manage_registry.py - Bộ quản lý sổ lưu trữ (Registry) cho VocabFlip Public Decks.
Nhiệm vụ:
1. Ghi nhận và theo dõi tất cả các Public Deck đã tạo (Metadata, chủ đề, số thẻ).
2. Lưu chỉ mục toàn bộ từ vựng (Vocabulary Index) theo từng ngôn ngữ để kiểm tra chống trùng lặp.
3. Kiểm tra trùng lặp chủ đề/tên deck trước khi tạo.
4. Lọc và phát hiện từ vựng đã có trong các deck trước đó.
5. Tự động đồng bộ sang định dạng Markdown (deck-registry.md) để dễ tra cứu.

Yêu cầu: Chỉ sử dụng thư viện chuẩn của Python (không cần cài thêm pip).
Môi trường khuyến nghị: D:\\Dev\\conda-envs\\py312\\python.exe
"""

import os
import re
import sys
import json
import argparse
import unicodedata
from datetime import datetime

# Xác định đường dẫn thư mục gốc của skill
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
SKILL_ROOT = os.path.abspath(os.path.join(SCRIPT_DIR, ".."))
REFERENCES_DIR = os.path.join(SKILL_ROOT, "references")
DEFAULT_REGISTRY_JSON = os.path.join(REFERENCES_DIR, "deck-registry.json")
DEFAULT_REGISTRY_MD = os.path.join(REFERENCES_DIR, "deck-registry.md")

def remove_accents(input_str):
    """Loại bỏ dấu tiếng Việt để so sánh tìm kiếm mềm dẻo."""
    if not input_str:
        return ""
    nfkd_form = unicodedata.normalize('NFD', input_str)
    return "".join([c for c in nfkd_form if not unicodedata.combining(c)]).lower()

def normalize_key(text):
    """Chuẩn hóa chuỗi tìm kiếm: chữ thường, bỏ dấu, bỏ ký tự đặc biệt."""
    if not text:
        return ""
    cleaned = remove_accents(text.strip().lower())
    cleaned = re.sub(r'[^a-z0-9\s]', ' ', cleaned)
    return re.sub(r'\s+', ' ', cleaned).strip()

def get_empty_registry():
    """Tạo cấu trúc Registry mặc định khi chưa có dữ liệu."""
    return {
        "version": "1.0",
        "last_updated": datetime.now().isoformat(),
        "total_decks": 0,
        "total_cards": 0,
        "decks": [],
        "vocabulary_index": {
            "en": {},  # "word": ["deck_id_1", ...]
            "ja": {},
            "zh": {},
            "vi": {}
        }
    }

def load_registry(filepath=DEFAULT_REGISTRY_JSON):
    """Tải registry từ file JSON, nếu chưa có thì khởi tạo mới."""
    if not os.path.exists(filepath):
        os.makedirs(os.path.dirname(filepath), exist_ok=True)
        reg = get_empty_registry()
        save_registry(reg, filepath)
        return reg
    try:
        with open(filepath, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception as e:
        print(f"[!] Lỗi khi đọc registry: {e}. Tạo registry mới.")
        return get_empty_registry()

def save_registry(registry_data, filepath=DEFAULT_REGISTRY_JSON):
    """Lưu registry vào file JSON."""
    os.makedirs(os.path.dirname(filepath), exist_ok=True)
    registry_data["last_updated"] = datetime.now().isoformat()
    # Tính lại tổng số
    registry_data["total_decks"] = len(registry_data.get("decks", []))
    registry_data["total_cards"] = sum(d.get("card_count", 0) for d in registry_data.get("decks", []))
    
    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(registry_data, f, ensure_ascii=False, indent=2)

def update_markdown_catalog(registry_data, md_filepath=DEFAULT_REGISTRY_MD):
    """Tự động xuất bảng tra cứu đẹp mắt sang file Markdown."""
    decks = registry_data.get("decks", [])
    total_decks = len(decks)
    total_cards = sum(d.get("card_count", 0) for d in decks)
    
    # Đếm theo ngôn ngữ
    lang_stats = {}
    for d in decks:
        lang = d.get("source_language", "other")
        lang_stats[lang] = lang_stats.get(lang, 0) + 1

    md_lines = [
        "# VocabFlip Public Decks - Sổ Lưu Trữ & Danh Mục Đã Xuất Bản",
        "",
        "> **Lưu ý**: Tài liệu này được tự động cập nhật bởi `manage_registry.py`. "
        "Trước khi tạo Deck mới, AI và nhà phát triển cần kiểm tra danh sách này để tránh trùng lặp chủ đề và từ vựng.",
        "",
        f"**Cập nhật lần cuối:** `{registry_data.get('last_updated', 'N/A')}`  ",
        f"**Tổng số Deck:** `{total_decks}` | **Tổng số thẻ (Cards):** `{total_cards}`  ",
        f"**Phân bổ ngôn ngữ:** " + ", ".join([f"`{k.upper()}`: {v} decks" for k, v in lang_stats.items()]),
        "",
        "---",
        "",
        "## 1. Bảng Tổng Hợp Các Bộ Thẻ (Deck Master Table)",
        "",
        "| STT | Tên Bộ Thẻ | Ngôn ngữ | Danh mục | Số thẻ | Tags | Ngày tạo | Ảnh bìa |",
        "|:---:|:---|:---:|:---:|:---:|:---|:---:|:---:|"
    ]

    for idx, d in enumerate(decks, 1):
        name = d.get("name", "Chưa đặt tên")
        lang_pair = f"{d.get('source_language', '?')} → {d.get('target_language', '?')}"
        category = d.get("category", "other")
        count = d.get("card_count", len(d.get("cards_sample", [])))
        tags = ", ".join([f"`{t}`" for t in d.get("tags", [])[:3]])
        created_at = d.get("created_at", "")[:10]
        has_cover = "✅ Cloud" if (d.get("image_url") or "").startswith("http") else ("🎨 Local" if d.get("image_path") else "❌ Không")
        
        md_lines.append(f"| {idx} | **{name}** | `{lang_pair}` | `{category}` | {count} | {tags} | {created_at} | {has_cover} |")

    md_lines.extend([
        "",
        "---",
        "",
        "## 2. Chi Tiết Từng Bộ Thẻ & Phạm Vi Từ Vựng",
        ""
    ])

    for idx, d in enumerate(decks, 1):
        name = d.get("name", "Chưa đặt tên")
        desc = d.get("description", "Không có mô tả")
        tags = ", ".join([f"`{t}`" for t in d.get("tags", [])])
        subtopics = ", ".join(d.get("subtopics", [])) or "Toàn diện"
        sample_words = ", ".join(d.get("cards_sample", [])[:15])
        if len(d.get("cards_sample", [])) > 15:
            sample_words += f", ... (+{len(d.get('cards_sample', [])) - 15} từ)"
            
        md_lines.extend([
            f"### {idx}. {name}",
            f"- **Ngôn ngữ:** `{d.get('source_language')}` → `{d.get('target_language')}` | **Danh mục:** `{d.get('category')}` | **Số lượng thẻ:** {d.get('card_count', 0)}",
            f"- **Mô tả:** {desc}",
            f"- **Chủ đề con:** {subtopics}",
            f"- **Tags:** {tags}",
            f"- **Từ vựng tiêu biểu:** {sample_words}",
            ""
        ])

    os.makedirs(os.path.dirname(md_filepath), exist_ok=True)
    with open(md_filepath, "w", encoding="utf-8") as f:
        f.write("\n".join(md_lines))
    print(f"[+] Đã cập nhật Markdown catalog: {md_filepath}")

def check_topic(query, registry_data):
    """Kiểm tra xem chủ đề hoặc tên deck có trùng lặp với deck đã có không."""
    q_norm = normalize_key(query)
    q_words = set(q_norm.split())
    matches = []

    for d in registry_data.get("decks", []):
        d_name = d.get("name", "")
        d_desc = d.get("description", "")
        d_tags = " ".join(d.get("tags", []))
        d_subtopics = " ".join(d.get("subtopics", []))
        
        full_text = f"{d_name} {d_desc} {d_tags} {d_subtopics}"
        full_norm = normalize_key(full_text)
        
        # Kiểm tra trùng chuỗi con
        if q_norm in full_norm or full_norm in q_norm:
            matches.append((d, 1.0))
            continue
            
        # Kiểm tra trùng từ khóa
        target_words = set(full_norm.split())
        overlap = q_words.intersection(target_words)
        if len(q_words) > 0:
            score = len(overlap) / len(q_words)
            if score >= 0.5:
                matches.append((d, score))

    return matches

def check_words(lang, words_list, registry_data):
    """
    Kiểm tra danh sách từ xem từ nào đã xuất hiện trong các deck trước của ngôn ngữ này.
    Trả về: (duplicates_dict, new_words_list)
    """
    lang = lang.lower()
    index = registry_data.get("vocabulary_index", {}).get(lang, {})
    
    # Chuẩn hóa chỉ mục từ đã có: word_clean -> deck_names
    indexed_map = {}
    for word, deck_list in index.items():
        indexed_map[word.strip().lower()] = deck_list

    duplicates = {}
    new_words = []

    for w in words_list:
        clean_w = w.strip()
        if not clean_w:
            continue
        lookup_w = clean_w.lower()
        if lookup_w in indexed_map:
            duplicates[clean_w] = indexed_map[lookup_w]
        else:
            new_words.append(clean_w)

    return duplicates, new_words

def register_deck_from_json(deck_json_path, image_prompt=None, registry_path=DEFAULT_REGISTRY_JSON):
    """
    Đọc file JSON của Deck, trích xuất thông tin và từ vựng,
    ghi vào registry và đồng bộ ra Markdown.
    """
    if not os.path.exists(deck_json_path):
        print(f"[!] Không tìm thấy file deck: {deck_json_path}")
        return False

    with open(deck_json_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    # Hỗ trợ cả 2 định dạng: {"decks": [{...}]} hoặc {...} trực tiếp
    if "decks" in data and isinstance(data["decks"], list) and len(data["decks"]) > 0:
        deck_obj = data["decks"][0]
    elif "name" in data and "cards" in data:
        deck_obj = data
    else:
        print("[!] Định dạng JSON không chứa dữ liệu deck hợp lệ.")
        return False

    registry = load_registry(registry_path)
    
    name = deck_obj.get("name", "").strip()
    source_lang = deck_obj.get("source_language", "en").strip().lower()
    target_lang = deck_obj.get("target_language", "vi").strip().lower()
    category = deck_obj.get("category", "other")
    tags = deck_obj.get("tags", [])
    desc = deck_obj.get("description", "")
    cards = deck_obj.get("cards", [])
    image_path = deck_obj.get("image_path")
    
    # Trích xuất danh sách từ
    front_words = []
    for c in cards:
        front = c.get("front", "").strip()
        if front:
            front_words.append(front)

    deck_id = deck_obj.get("id") or deck_obj.get("short_id") or re.sub(r'[^a-zA-Z0-9]', '_', name.lower())[:16]

    # Kiểm tra xem deck đã có trong registry chưa (dựa theo tên)
    existing_idx = -1
    for idx, d in enumerate(registry.get("decks", [])):
        if d.get("name", "").strip().lower() == name.lower():
            existing_idx = idx
            break

    deck_entry = {
        "id": deck_id,
        "name": name,
        "description": desc,
        "source_language": source_lang,
        "target_language": target_lang,
        "category": category,
        "tags": tags,
        "card_count": len(cards),
        "created_at": datetime.now().isoformat(),
        "image_path": image_path,
        "cover_image_prompt": image_prompt,
        "cards_sample": front_words
    }

    if existing_idx >= 0:
        print(f"[*] Cập nhật lại bộ thẻ đã có: '{name}'")
        registry["decks"][existing_idx] = deck_entry
    else:
        print(f"[+] Thêm mới bộ thẻ vào registry: '{name}' ({len(cards)} thẻ)")
        registry["decks"].append(deck_entry)

    # Cập nhật vocabulary_index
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

    # Lưu lại
    save_registry(registry, registry_path)
    update_markdown_catalog(registry)
    print(f"[🎉] Đã ghi nhận thành công '{name}' vào Registry!")
    return True

def print_stats(registry_data):
    """In bảng thống kê hiện trạng của Registry."""
    decks = registry_data.get("decks", [])
    total_decks = len(decks)
    total_cards = sum(d.get("card_count", 0) for d in decks)
    
    print("\n=======================================================")
    print("           VOCABFLIP DECK REGISTRY STATS              ")
    print("=======================================================")
    print(f"- Tổng số Deck đã xuất bản : {total_decks}")
    print(f"- Tổng số thẻ từ vựng      : {total_cards}")
    print(f"- Cập nhật lần cuối         : {registry_data.get('last_updated', 'N/A')}")
    print("-------------------------------------------------------")
    
    by_lang = {}
    for d in decks:
        l = d.get("source_language", "khác")
        by_lang[l] = by_lang.get(l, 0) + 1
        
    for l, count in by_lang.items():
        words_in_lang = len(registry_data.get("vocabulary_index", {}).get(l, {}))
        print(f"  * Ngôn ngữ {l.upper():<4} : {count} decks (kho từ vựng: {words_in_lang} mục)")
    print("=======================================================\n")

def main():
    parser = argparse.ArgumentParser(description="Bộ công cụ quản lý Deck Registry & Kiểm tra trùng lặp cho VocabFlip")
    parser.add_argument("--check-topic", help="Kiểm tra xem chủ đề / tên deck đã tồn tại chưa")
    parser.add_argument("--check-words", action="store_true", help="Kiểm tra danh sách từ vựng có bị trùng lặp không")
    parser.add_argument("--lang", help="Mã ngôn ngữ nguồn (en, ja, zh, vi) khi kiểm tra từ")
    parser.add_argument("--words", help="Chuỗi từ vựng cách nhau bằng dấu phẩy (vd: 'apple, banana, orange')")
    parser.add_argument("--words-file", help="File txt chứa danh sách từ vựng (mỗi từ một dòng)")
    parser.add_argument("--register", action="store_true", help="Đăng ký một deck mới từ file JSON vào registry")
    parser.add_argument("-d", "--deck-file", help="Đường dẫn tới file deck JSON")
    parser.add_argument("--image-prompt", help="Prompt đã dùng để tạo ảnh bìa AI cho deck")
    parser.add_argument("--stats", action="store_true", help="Hiển thị thống kê số lượng deck và từ vựng")
    parser.add_argument("--export-words", help="Xuất toàn bộ từ vựng đã có của một ngôn ngữ ra file text")
    parser.add_argument("--sync-md", action="store_true", help="Tạo lại file deck-registry.md từ JSON")

    args = parser.parse_args()
    registry = load_registry()

    if args.stats:
        print_stats(registry)
        return

    if args.sync_md:
        update_markdown_catalog(registry)
        return

    if args.check_topic:
        print(f"[-] Đang kiểm tra chủ đề: '{args.check_topic}'...")
        matches = check_topic(args.check_topic, registry)
        if matches:
            print(f"\n[⚠️ CẢNH BÁO] Phát hiện {len(matches)} deck có chủ đề tương tự:")
            for d, score in matches:
                print(f"  - Tên: {d.get('name')} | Ngôn ngữ: {d.get('source_language')} -> {d.get('target_language')} | Độ tương đồng: {int(score*100)}%")
                print(f"    Mô tả: {d.get('description')}")
                print(f"    Tags: {', '.join(d.get('tags', []))}")
        else:
            print("[✅ AN TOÀN] Không tìm thấy deck nào trùng lặp với chủ đề này. Bạn có thể tiến hành tạo!")
        return

    if args.check_words:
        if not args.lang:
            print("[!] Thiếu tham số --lang (ví dụ: --lang en)")
            sys.exit(1)
            
        word_list = []
        if args.words:
            word_list = [w.strip() for w in args.words.split(",") if w.strip()]
        elif args.words_file and os.path.exists(args.words_file):
            with open(args.words_file, "r", encoding="utf-8") as f:
                word_list = [line.strip() for line in f if line.strip()]
        else:
            print("[!] Vui lòng cung cấp --words hoặc --words-file")
            sys.exit(1)

        print(f"[-] Đang kiểm tra {len(word_list)} từ vựng ({args.lang})...")
        duplicates, new_words = check_words(args.lang, word_list, registry)
        
        dup_count = len(duplicates)
        new_count = len(new_words)
        total = dup_count + new_count
        rate = (dup_count / total * 100) if total > 0 else 0
        
        print(f"\n[*] Kết quả kiểm tra từ vựng:")
        print(f"- Tổng số từ kiểm tra : {total}")
        print(f"- Từ mới hợp lệ       : {new_count} ({(new_count/total*100) if total else 0:.1f}%)")
        print(f"- Từ bị trùng lặp     : {dup_count} ({rate:.1f}%)")
        
        if duplicates:
            print(f"\n[!] Chi tiết các từ bị trùng và deck nguồn:")
            for w, source_decks in list(duplicates.items())[:20]:
                print(f"  • {w} -> có trong: {', '.join(source_decks)}")
            if len(duplicates) > 20:
                print(f"  ... và còn {len(duplicates) - 20} từ trùng lặp khác.")
        else:
            print("\n[🎉 TUYỆT VỜI] 100% từ vựng đều mới, không có từ nào bị trùng lặp!")
        return

    if args.register:
        if not args.deck_file:
            print("[!] Cần cung cấp đường dẫn file deck qua -d hoặc --deck-file")
            sys.exit(1)
        register_deck_from_json(args.deck_file, args.image_prompt)
        return

    if args.export_words:
        lang = args.export_words.lower()
        words = list(registry.get("vocabulary_index", {}).get(lang, {}).keys())
        out_file = f"words_{lang}.txt"
        with open(out_file, "w", encoding="utf-8") as f:
            for w in sorted(words):
                f.write(f"{w}\n")
        print(f"[+] Đã xuất {len(words)} từ ({lang}) ra file: {out_file}")
        return

    parser.print_help()

if __name__ == "__main__":
    main()
