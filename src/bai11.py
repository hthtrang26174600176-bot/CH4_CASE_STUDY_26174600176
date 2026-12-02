# Nhập danh sách trái cây
raw = input("Nhập danh sách trái cây: ")

# Tách danh sách và chuẩn hóa chữ thường
fruits = [x.strip().lower() for x in raw.split(",")]

# Tạo từ điển đếm số lượng
counts = {
    "apple": fruits.count("apple"),
    "banana": fruits.count("banana"),
    "orange": fruits.count("orange"),
    "mango": fruits.count("mango")
}

# In kết quả
for fruit, count in counts.items():
    print(f"{fruit}: {count}")