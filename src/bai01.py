raw = input("Nhập thông tin sinh viên: ")

parts = raw.split(";")

if len(parts) != 3:
    print("SAI CAU TRUC")
else:
    ma_sv = parts[0].strip().upper()
    ho_ten = parts[1].strip().upper()
    lop = parts[2].strip().upper()

    print(f"{ma_sv} | {ho_ten} | {lop}")