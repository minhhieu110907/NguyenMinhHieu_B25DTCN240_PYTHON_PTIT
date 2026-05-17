number_list = []

n = int(input("Nhập số phần tử: "))

if n == 0:
    print("Không có số lớn nhất")
else:
    for i in range(n):
        x = int(input(f"Nhập phần tử thứ {i}: "))
        number_list.append(x)

    max_val = number_list[0]
    pos = 0

    for i in range(1, n):
        if number_list[i] > max_val:
            max_val = number_list[i]
            pos = i

    print(f"Số lớn nhất: {max_val}")
    print(f"Vị trí: {pos}")