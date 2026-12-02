raw = input("Nhập danh sách điểm: ")
scores = [int(x.strip()) for x in raw.split(",")]

i = int(input("Nhập vị trí cần sửa: "))
new_score = int(input("Nhập điểm mới7,8,9: "))

if 0 <= i < len(scores):
    scores[i] = new_score
    print(",".join(str(x) for x in scores))
else:
    print("VỊ TRÍ KHÔNG HỢP LỆ")