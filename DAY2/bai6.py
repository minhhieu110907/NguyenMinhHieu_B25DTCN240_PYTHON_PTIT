a = int(input("Nhap a: "))
b = int(input("Nhap b: "))

print("Cac so nguyen to trong doan [a, b] la:")

for n in range(a, b + 1):
    if n < 2:
        continue

    la_so_nguyen_to = True

    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            la_so_nguyen_to = False
            break

    if la_so_nguyen_to:
        print(n)