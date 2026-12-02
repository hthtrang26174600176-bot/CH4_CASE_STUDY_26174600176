
raw = input("Nhập danh sách điểm")

scores = [float(x.strip()) for x in raw.split(",")]

dat = 0
chua_dat = 0

for score in scores:
    if score >= 5:
        dat += 1
    else:
        chua_dat += 1   

print(f"DAT: {dat} | CHUA DAT: {chua_dat}")
