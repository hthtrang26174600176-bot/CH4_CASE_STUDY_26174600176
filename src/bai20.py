# Hàm thống kê điểm sinh viên
def summarize(students):
    total_students = len(students)

    passed = 0
    total_score = 0

    for student in students:
        score = student["score"]

        total_score += score

        if score >= 5:
            passed += 1

    average = total_score / total_students

    return total_students, passed, average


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


# Gọi hàm thống kê
total, passed, average = summarize(students)

# In kết quả
print(f"SỐ SV: {total} | ĐẠT: {passed} | TB: {average:.2f}")