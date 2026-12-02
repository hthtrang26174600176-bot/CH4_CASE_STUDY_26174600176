def find_positions(numbers, target):
    first = -1
    last = -1

    for i in range(len(numbers)):
        if numbers[i] == target:
            if first == -1:
                first = i
            last = i

    return first, last


raw = input("Nhập danh sách số: ")
numbers = [int(x.strip()) for x in raw.split(",")]

target = int(input("Nhap so can tim: "))

first, last = find_positions(numbers, target)

if first == -1:
    print("KHONG TIM THAY")
else:
    print(f"DAU: {first} | CUOI: {last}")