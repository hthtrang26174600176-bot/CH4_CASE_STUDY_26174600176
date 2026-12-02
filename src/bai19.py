# Hàm kiểm tra điều kiện
def is_eligible(score):
    return score >= 8.0


# Nhập danh sách mã sinh viên và điểm
raw = input("Nhập danh sách sinh viên: ")

students = []

for item in raw.split(","):
    student_id, score = item.split(":")

    student = {
        "id": student_id.strip(),
        "score": float(score.strip())
    }

    students.append(student)


# Lọc sinh viên đủ điều kiện
eligible_students = []

for student in students:
    if is_eligible(student["score"]):
        eligible_students.append(student["id"])


# In kết quả
if len(eligible_students) == 0:
    print("KHÔNG CÓ")
else:
    print(f"SỐ SV: {len(eligible_students)}")
    print("MÃ SV: " + ",".join(eligible_students))