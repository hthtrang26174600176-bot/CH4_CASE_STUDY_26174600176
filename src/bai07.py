raw = input("Nhập danh sách tên: ")

names = []
seen = []

for item in raw.split(","):
    name = item.strip()

    if name != "" and name.lower() not in seen:
        names.append(name)
        seen.append(name.lower())

if len(names) == 0:
    print("DANH SACH RONG")
else:
    print(f"SO TEN: {len(names)}")
    print("TEN: " + ",".join(names))
