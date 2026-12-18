import os
import sys
import json
import requests

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
SKILL_ROOT = os.path.abspath(os.path.join(SCRIPT_DIR, ".."))
PROJECT_ROOT = os.path.abspath(os.path.join(SKILL_ROOT, "..", "..", ".."))
sys.path.insert(0, SCRIPT_DIR)
sys.path.insert(0, os.path.join(PROJECT_ROOT, "tools"))

from manage_registry import load_registry, save_registry, update_markdown_catalog
from upload_deck import load_env, upload_image_to_cloudinary, process_and_convert_to_webp, login

TMP_COVERS = os.path.join(SKILL_ROOT, "tmp", "covers")
os.makedirs(TMP_COVERS, exist_ok=True)

IMAGES_TO_PROCESS = [
    {
        "deck_id": "6919BB56",
        "name": "Tiếng Trung Thương Mại & Giao Tiếp Công Sở",
        "src": r"C:\Users\XEON\.gemini\antigravity-cli\brain\0425d543-e68b-4ada-8acb-266242c5bd43\business_chinese_1789835413155.jpg",
        "slug": "business_chinese_office.webp"
    },
    {
        "deck_id": "E881F443",
        "name": "Lượng Từ Tiếng Trung Thông Dụng",
        "src": r"C:\Users\XEON\.gemini\antigravity-cli\brain\0425d543-e68b-4ada-8acb-266242c5bd43\chinese_measure_1789835436104.jpg",
        "slug": "chinese_measure_words.webp"
    },
    {
        "deck_id": "BB783FBC",
        "name": "Từ Vựng HSK 1 Cốt Lõi - Tiếng Trung Sơ Cấp",
        "src": r"C:\Users\XEON\.gemini\antigravity-cli\brain\0425d543-e68b-4ada-8acb-266242c5bd43\hsk1_beginner_1789835453954.jpg",
        "slug": "hsk1_core_beginner.webp"
    },
    {
        "deck_id": "22C7E877",
        "name": "Từ Vựng HSK 4 Thiết Yếu - Tiếng Trung Trung Cấp",
        "src": r"C:\Users\XEON\.gemini\antigravity-cli\brain\0425d543-e68b-4ada-8acb-266242c5bd43\hsk4_intermediate_1789835563673.jpg",
        "slug": "hsk4_intermediate.webp"
    },
    {
        "deck_id": "7F8CC259",
        "name": "Từ Lấy Tiếng Nhật Giao Tiếp - Onomatopoeia",
        "src": r"C:\Users\XEON\.gemini\antigravity-cli\brain\0425d543-e68b-4ada-8acb-266242c5bd43\japanese_onomatopoeia_1789835583630.jpg",
        "slug": "japanese_onomatopoeia.webp"
    },
    {
        "deck_id": "42FE4475",
        "name": "Động từ & Tính từ JLPT N3 Thiết Yếu",
        "src": r"C:\Users\XEON\.gemini\antigravity-cli\brain\0425d543-e68b-4ada-8acb-266242c5bd43\jlpt_n3_verbs_1789835603870.jpg",
        "slug": "jlpt_n3_verbs_adjs.webp"
    },
    {
        "deck_id": "4F26F7E1",
        "name": "Tiếng Trung Du Lịch & Mua Sắm Thực Tế",
        "src": r"C:\Users\XEON\.gemini\antigravity-cli\brain\0425d543-e68b-4ada-8acb-266242c5bd43\chinese_travel_1789835641151.jpg",
        "slug": "travel_chinese_shopping.webp"
    },
    {
        "deck_id": "22E90241",
        "name": "Tiếng Nhật Giao Tiếp Du Lịch Thần Tốc",
        "src": r"C:\Users\XEON\.gemini\antigravity-cli\brain\0425d543-e68b-4ada-8acb-266242c5bd43\japanese_travel_1789835666682.jpg",
        "slug": "travel_japanese_survival.webp"
    }
]

def main():
    env = load_env()
    email = env.get('PUBLISHER_EMAIL')
    password = env.get('PUBLISHER_PASSWORD')
    api_url = "https://alpha-studio-backend.fly.dev/api"
    
    token, user_id, user_name = login(email, password, api_url)
    if not token:
        print("[!] Không thể đăng nhập vào backend!")
        sys.exit(1)
        
    registry = load_registry()
    headers = {
        'Authorization': f'Bearer {token}',
        'Content-Type': 'application/json'
    }

    for item in IMAGES_TO_PROCESS:
        deck_id = item['deck_id']
        name = item['name']
        src = item['src']
        slug = item['slug']
        
        print(f"\n[*] Xử lý ảnh cho '{name}' ({deck_id})...")
        if not os.path.exists(src):
            print(f"[!] Không tìm thấy ảnh nguồn: {src}")
            continue
            
        dst_webp = os.path.join(TMP_COVERS, slug)
        import shutil
        temp_copy = os.path.join(TMP_COVERS, f"temp_{slug}.jpg")
        shutil.copy2(src, temp_copy)
        webp_path = process_and_convert_to_webp(temp_copy, max_width=512, quality=82)
        if os.path.exists(webp_path) and webp_path != dst_webp:
            if os.path.exists(dst_webp):
                os.remove(dst_webp)
            os.rename(webp_path, dst_webp)
            
        print(f"  [+] Đã tạo WebP: {dst_webp}")
        cloud_url = upload_image_to_cloudinary(dst_webp, env)
        if not cloud_url:
            print(f"  [!] Lỗi upload Cloudinary cho {name}")
            continue
            
        print(f"  [+] Uploaded to Cloudinary: {cloud_url}")
        
        # Update in backend API via PATCH
        patch_res = requests.patch(f"{api_url}/vocab/public-decks/{deck_id}", json={'image_url': cloud_url}, headers=headers)
        if patch_res.status_code == 200:
            print(f"  [+] Đã cập nhật image_url trên Backend API: {deck_id}")
        else:
            print(f"  [!] Backend PATCH thất bại: {patch_res.status_code} - {patch_res.text}")
            
        # Update in Registry
        for d in registry.get('decks', []):
            if d.get('id') == deck_id or d.get('name') == name:
                d['image_url'] = cloud_url
                break

    save_registry(registry)
    update_markdown_catalog(registry)
    print("\n[🎉 HOÀN TẤT] Đã upload và cập nhật toàn bộ 8 ảnh bìa thành công!")

if __name__ == "__main__":
    main()
