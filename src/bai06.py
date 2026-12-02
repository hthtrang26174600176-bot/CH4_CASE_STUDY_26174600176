raw = input("Nhập danh sách điểm: ")

scores = [int(x.strip()) for x in raw.split(",")]

for i in range(len(scores)):
    for j in range(i + 1, len(scores)):
        if scores[i] < scores[j]:
            scores[i], scores[j] = scores[j], scores[i]

print(",".join(str(x) for x in scores))
