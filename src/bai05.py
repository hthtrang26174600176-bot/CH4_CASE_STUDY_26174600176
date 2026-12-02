
raw = input("Nhập danh sách điểm: ")

scores = [float(x.strip()) for x in raw.split(",")]

scholarship = []

for score in scores:
    if score >= 8.0:
        scholarship.append(score)

if len(scholarship) == 0:
    print("KHONG CO")
else:
    print(f"SO DIEM: {len(scholarship)}")
    print("DIEM: " + ",".join(f"{x:.1f}" for x in scholarship))
