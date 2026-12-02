# Nhập danh sách môn học và điểm
raw = input("Nhập danh sách môn học và điểm: ")

# Tạo từ điển
subjects = {}

for item in raw.split(","):
    name, score = item.split(":")

    name = name.strip().lower()
    score = float(score.strip())

    subjects[name] = score

# Nhập tên môn cần tìm
target = input("Nhập tên môn cần tìm: ").strip().lower()

# Tra cứu điểm
result = subjects.get(target)

if result is None:
    print("KHÔNG CÓ MÔN HỌC")
else:
    print(f"ĐIỂM: {result:.1f}")