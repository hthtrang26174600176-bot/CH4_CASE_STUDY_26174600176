def merge_scores(group1, group2):
    result = group1 + group2
    return result


# Nhập danh sách điểm thứ nhất
raw1 = input("Nhập danh sách điểm thứ nhất: ")
group1 = [int(x.strip()) for x in raw1.split(",")]

# Nhập danh sách điểm thứ hai
raw2 = input("Nhập danh sách điểm thứ hai: ")
group2 = [int(x.strip()) for x in raw2.split(",")]

# Gọi hàm để gộp hai danh sách
result = merge_scores(group1, group2)

# In kết quả
print(f"SỐ LƯỢNG: {len(result)}")
print("ĐIỂM: " + ",".join(str(x) for x in result))