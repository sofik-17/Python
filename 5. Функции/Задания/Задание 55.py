def is_armstrong(n):
    a = n
    count = 0
    while a > 0:
        count += 1
        a //= 10
    a = n
    b = 0
    while a > 0:
        c = a % 10
        b += c ** count
        a //= 10
    return b == n


a = int(input())
b = int(input())
c = 0
for i in range(a,b+1):
    if is_armstrong(i):
        if c > 0:
            print("", end="")
        print(i, end=" ")
        c += 1
if c == 0:
    print("Нет чисел Армстронга")


