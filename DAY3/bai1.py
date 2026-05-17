number_list = []
n = int(input("Nhập vào số lượng phần tử trong mảng: "))


for i in range (0,n,1):
    x= int(input(f"Nhập phần tử thứ {i}: "))
    number_list.append(x)

found = False
for i in range(n):
    if number_list[i] >= 10:
        print(number_list[i], end= " ")
        found = True

if found == False:
    print("Không có số nào lớn hơn 10")