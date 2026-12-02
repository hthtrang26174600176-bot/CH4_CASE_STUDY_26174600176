# Nhập danh sách mã hàng và số lượng
raw = input("Nhập danh sách hàng hóa: ")

# Tạo từ điển lưu kho
inventory = {}

for item in raw.split(","):
    code, quantity = item.split(":")

    code = code.strip().upper()
    quantity = int(quantity.strip())

    inventory[code] = quantity

# Nhập mã hàng cần bán
target = input("Nhập mã hàng cần bán: ").strip().upper()

# Nhập số lượng cần bán
sold = int(input("Nhập số lượng cần bán: "))

# Kiểm tra mã hàng và số lượng
if target not in inventory:
    print("KHÔNG CÓ MÃ")
elif sold > inventory[target]:
    print("KHÔNG ĐỦ HÀNG")
else:
    inventory[target] -= sold
    print(f"MÃ: {target} | CÒN LẠI: {inventory[target]}")