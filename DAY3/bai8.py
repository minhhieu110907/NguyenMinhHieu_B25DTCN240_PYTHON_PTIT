a = []

while True:
    print("\n================== MENU ===================")
    print("1. Nhập mảng")
    print("2. In mảng")
    print("3. Số chẵn và tổng")
    print("4. Max và Min")
    print("5. Số nguyên tố và tổng")
    print("6. Thống kê phần tử")
    print("7. Thêm phần tử")
    print("8. Thoát")
    print("==========================================")

    choice = int(input("Lựa chọn của bạn: "))

    if choice == 1:
        a = []
        n = int(input("Nhập số phần tử: "))
        for i in range(n):
            x = int(input(f"a[{i}] = "))
            a.append(x)

    elif choice == 2:
        print(a)

    elif choice == 3:
        tong = 0
        for x in a:
            if x % 2 == 0:
                print(x, end=" ")
                tong += x
        print("\nTổng =", tong)

    elif choice == 4:
        if len(a) > 0:
            print("Max =", max(a))
            print("Min =", min(a))
        else:
            print("Mảng rỗng")

    elif choice == 5:
        tong = 0
        co = False

        for x in a:
            if x >= 2:
                ok = True
                for i in range(2, x):
                    if x % i == 0:
                        ok = False
                        break
                if ok:
                    print(x, end=" ")
                    tong += x
                    co = True

        if co:
            print("\nTổng =", tong)
        else:
            print("Không có số nguyên tố")

    elif choice == 6:
        x = int(input("Nhập số cần thống kê: "))
        dem = 0
        for i in range(len(a)):
            if a[i] == x:
                dem += 1
        print("Số lần xuất hiện:", dem)

    elif choice == 7:
        x = int(input("Nhập giá trị cần thêm: "))
        vt = int(input("Nhập vị trí cần thêm: "))
        a.insert(vt, x)
        print("Mảng sau khi thêm:", a)

    elif choice == 8:
        print("Thoát chương trình")
        break

    else:
        print("Lựa chọn không hợp lệ")