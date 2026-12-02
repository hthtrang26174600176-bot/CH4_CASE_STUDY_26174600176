def count_attendance(records):
    result = {}

    for class_code, attendance in records:
        class_code = class_code.strip().upper()

        if class_code in result:
            result[class_code] += attendance
        else:
            result[class_code] = attendance

    return result


# Nhập danh sách lớp và số người có mặt
raw = input("Nhập danh sách lớp và số người có mặt: ")

records = []

for item in raw.split(","):
    class_code, attendance = item.split(":")

    class_code = class_code.strip().upper()
    attendance = int(attendance.strip())

    records.append((class_code, attendance))

# Gọi hàm thống kê
result = count_attendance(records)

# Nhập lớp cần tìm
target = input("Nhập mã lớp cần tìm: ").strip().upper()

# Kiểm tra và in kết quả
if target in result:
    print(f"CÓ MẶT: {result[target]}")
else:
    print("KHÔNG CÓ LỚP")