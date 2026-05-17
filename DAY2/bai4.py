n = int(input("Nhap so nguyen duong n: "))

temp = n
dao_nguoc = 0

while temp > 0:
    chu_so = temp % 10
    dao_nguoc = dao_nguoc * 10 + chu_so
    temp //= 10

if n == dao_nguoc:
    print(n, "la so doi xung")
else:
    print(n, "khong phai so doi xung")