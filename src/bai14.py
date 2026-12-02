# Nhập danh sách môn học và điểm
raw = input("Nhập danh sách môn học và điểm: ")

# Tạo từ điển
subjects = {}

for item in raw.split(","):
    name, score = item.split(":")

    name = name.strip().lower()
    score = float(score.strip())

    subjects[name] = score

# Nhập tên môn học cần cập nhật
target = input("Nhập tên môn học cần cập nhật: ").strip().lower()

# Nhập điểm mới
new_score = float(input("Nhập điểm mới: "))

# Kiểm tra và cập nhật
if target in subjects:
    old_score = subjects[target]
    subjects[target] = new_score

    print(f"ĐIỂM CŨ: {old_score:.1f} | ĐIỂM MỚI: {new_score:.1f}")
else:
    print("KHÔNG CÓ MÔN HỌC")