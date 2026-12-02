
raw = input("Nhập danh sách điểm: ")

scores = [float(x.strip()) for x in raw.split(",")]

n = len(scores)
min_score = min(scores)
max_score = max(scores)
average = sum(scores) / n

print(f"N: {n} | MIN: {min_score:.2f} | MAX: {max_score:.2f} | TB: {average:.2f}")
