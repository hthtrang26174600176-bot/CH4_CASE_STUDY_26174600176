# Nhập danh sách sản phẩm
raw = input("Nhập danh sách sản phẩm: ")

# Tạo từ điển lưu thông tin giỏ hàng
cart = {}

for item in raw.split(","):
    code, price, quantity = item.split(":")

    code = code.strip().upper()
    price = int(price.strip())
    quantity = int(quantity.strip())

    cart[code] = (price, quantity)

# Khởi tạo các biến tính toán
total_items = 0
total_money = 0

# Tính tổng số lượng và tổng tiền
for price, quantity in cart.values():
    total_items += quantity
    total_money += price * quantity

# In kết quả
print(
    f"SỐ LOẠI: {len(cart)} | "
    f"TỔNG MÓN: {total_items} | "
    f"TỔNG TIỀN: {total_money}"
)