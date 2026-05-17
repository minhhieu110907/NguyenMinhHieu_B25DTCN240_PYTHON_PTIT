number_list = []

n = int(input("Nhập n: "))

if n < 0:
    print("Số lượng phần tử không được âm")

elif n == 0:
    print("Mảng không có phần tử")

else:
    for i in range(n):
        x = input(f"Nhập phần tử thứ {i}: ")
        number_list.append(x)

    total = 0
    found = False

    for x in number_list:
        if x.lstrip("-").isdigit():  
            total += int(x)
            found = True

    if found == False:
        print("Không có phần tử nào là số")
    else:
        print(total)