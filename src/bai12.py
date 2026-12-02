def summarize_quantities(quantities):
    total = sum(quantities)

    count = 0
    for quantity in quantities:
        if quantity > 0:
            count += 1

    maximum = max(quantities)

    return total, count, maximum


# Nhập danh sách số lượng
raw = input("Nhập danh sách số lượng: ")
quantities = [int(x.strip()) for x in raw.split(",")]

# Gọi hàm
total, count, maximum = summarize_quantities(quantities)

# In kết quả
print(f"TỔNG: {total} | LOẠI CÓ HÀNG: {count} | MAX: {maximum}")