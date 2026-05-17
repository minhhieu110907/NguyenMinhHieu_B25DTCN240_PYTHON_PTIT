number_list = []

n = int(input("Nhập n: "))

if n == 0:
    print("Không có ký tự số")

else:
    for i in range(n):
        x = input(f"Nhập ký tự thứ {i}: ")
        number_list.append(x)

    found = False

    for x in number_list:
        if x.isdigit():
            print(x, end=" ")
            found = True

    if found == False:
        print("Không có ký tự số")