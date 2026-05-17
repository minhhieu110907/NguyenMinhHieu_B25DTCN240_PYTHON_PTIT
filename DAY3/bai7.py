number_list = []

n = int(input("Nhập n: "))

if n < 0:
    print("Số lượng phần tử không được nhỏ hơn 0")

elif n == 0:
    print("Không phải dãy số fibonacci")

else:
    for i in range(n):
        x = int(input(f"Nhập phần tử thứ {i}: "))
        number_list.append(x)

    if n < 3:
        print("Là dãy số fibonacci")
    else:
        is_fib = True

        for i in range(2, n):
            if number_list[i] != number_list[i-1] + number_list[i-2]:
                is_fib = False
                break

        if is_fib:
            print("Là dãy số fibonacci")
        else:
            print("Không phải dãy số fibonacci")


            