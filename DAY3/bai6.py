number_list = []

n = int(input("Nhập n: "))

if n < 0:
    print("Số lượng phần tử không được nhỏ hơn 0")

elif n == 0:
    print("Mảng không có phần tử nào")

else:
    for i in range(n):
        x = int(input(f"Nhập phần tử thứ {i}: "))
        number_list.append(x)

    max1 = None
    max2 = None

    for x in number_list:
        if max1 is None or x > max1:
            max2 = max1
            max1 = x
        elif x != max1 and (max2 is None or x > max2):
            max2 = x

    print(max2)