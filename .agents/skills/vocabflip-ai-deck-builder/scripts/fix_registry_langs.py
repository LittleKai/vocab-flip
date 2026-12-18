#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
fix_registry_langs.py - Chuẩn hóa lại source_language và target_language trong deck-registry.json
"""

import json
from manage_registry import DEFAULT_REGISTRY_JSON, save_registry, update_markdown_catalog

with open(DEFAULT_REGISTRY_JSON, "r", encoding="utf-8") as f:
    registry = json.load(f)

for d in registry.get("decks", []):
    name = d.get("name", "")
    if "HSK" in name or "Tiếng Trung" in name:
        d["source_language"] = "zh"
        d["target_language"] = "vi"
    elif "JLPT" in name or "Tiếng Nhật" in name:
        d["source_language"] = "ja"
        d["target_language"] = "vi"
    elif "TOEIC" in name or "IELTS" in name or "Tiếng Anh" in name:
        d["source_language"] = "en"
        d["target_language"] = "vi"

# Cập nhật lại vocabulary_index cho chính xác
vocab_index = {"en": {}, "ja": {}, "zh": {}, "vi": {}}
for d in registry.get("decks", []):
    lang = d.get("source_language", "en")
    if lang not in vocab_index:
        vocab_index[lang] = {}
    deck_name = d.get("name", "")
    for w in d.get("cards_sample", []):
        w_clean = w.strip()
        if not w_clean:
            continue
        if w_clean not in vocab_index[lang]:
            vocab_index[lang][w_clean] = []
        if deck_name not in vocab_index[lang][w_clean]:
            vocab_index[lang][w_clean].append(deck_name)

registry["vocabulary_index"] = vocab_index
save_registry(registry)
update_markdown_catalog(registry)
print("[+] Đã chuẩn hóa lại ngôn ngữ và index trong registry thành công!")
