
raw = input("Nhập danh sách từ khóa: ")

keywords = []

for item in raw.split(","):
    word = item.strip().lower()

    if word != "":
        keywords.append(word)

if len(keywords) == 0:
    print("DANH SACH RONG")
else:
    print(f"SO LUONG: {len(keywords)}")
    print("DANH SACH: " + " | ".join(keywords))
