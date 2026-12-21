def sum_divisors(n):
    a = 1
    for i in range(2,n):
        if n % i == 0:
            a += i
    return a


N = int(input())
a = 0
for i in range(1,N+1):
    b = sum_divisors(i)
    if i > b and sum_divisors(b) == i:
        if a > 0:
            print(",", end=" ")
        print(f"({b}, {i})", end = "")
        a += 1
if a == 0:
    print("Нет дружественных чисел")

