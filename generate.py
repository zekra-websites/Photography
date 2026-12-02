import json
from pathlib import Path
from urllib.parse import quote

# بيانات العملاء
# الباسورد - اسم العميل - اسم فولدر الصور

CLIENTS = {
    "123456": {
        "name": "أحمد ومحمد",
        "folder": "client1"
    },

    "654321": {
        "name": "سارة",
        "folder": "client2"
    }
}

# أنواع الصور
IMAGE_EXTENSIONS = {
    ".jpg",
    ".jpeg",
    ".png",
    ".webp",
    ".gif"
}

IMAGES_DIR = Path("images")

result = {}

for password, client in CLIENTS.items():

    folder_name = client["folder"]

    client_folder = IMAGES_DIR / folder_name

    if not client_folder.exists():
        print(f"الفولدر مش موجود: {client_folder}")
        continue

    photos = []

    # قراءة الصور تلقائيًا
    for image in sorted(client_folder.iterdir()):

        if not image.is_file():
            continue

        if image.suffix.lower() not in IMAGE_EXTENSIONS:
            continue

        # تحويل المسافات والرموز في أسماء الملفات
        # إلى روابط مناسبة للموقع
        encoded_name = quote(image.name)

        photo_url = (
            f"images/{folder_name}/{encoded_name}"
        )

        photos.append({
            "name": image.name,
            "url": photo_url
        })

    result[password] = {
        "name": client["name"],
        "photos": photos
    }

    print(
        f"{client['name']}: "
        f"تم العثور على {len(photos)} صورة"
    )

# إنشاء ملف بيانات العملاء
with open("clients.json", "w", encoding="utf-8") as file:

    json.dump(
        result,
        file,
        ensure_ascii=False,
        indent=4
    )

print("\nتم إنشاء clients.json بنجاح!")
