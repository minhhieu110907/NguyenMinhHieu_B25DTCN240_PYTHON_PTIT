number_list = []

n = int(input("Nhập n: "))

if n < 0:
    print("Số lượng phần tử không hợp lệ")

elif n == 0:
    print("Mảng không có phần tử")

else:
    for i in range(n):
        x = float(input(f"Nhập phần tử thứ {i}: "))
        number_list.append(x)

    count = 0

    for x in number_list:
        if x < 0:
            count += 1

    print(count)