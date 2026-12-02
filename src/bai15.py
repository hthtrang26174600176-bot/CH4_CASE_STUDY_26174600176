def analyze_subjects(subjects):
    highest_subject = ""
    highest_score = -1
    total = 0

    for name, score in subjects.items():
        total += score

        if score > highest_score:
            highest_score = score
            highest_subject = name

    average = total / len(subjects)

    return highest_subject, highest_score, average


# Nhập danh sách môn học và điểm
raw = input("Nhập danh sách môn học và điểm: ")

subjects = {}

for item in raw.split(","):
    name, score = item.split(":")
    name = name.strip().lower()
    score = float(score.strip())

    subjects[name] = score

# Gọi hàm
name, highest, average = analyze_subjects(subjects)

# In kết quả
print(f"MON CAO NHAT: {name} | DIEM: {highest:.2f}")
print(f"TB: {average:.2f}")