def is_palindrome(n):
    c = n
    a = 0
    while n > 0:
        b = n % 10
        a = a * 10 + b
        n //= 10
    return a == c


a = int(input())
b = int(input())
count = 0
num = a
while num <= b:
    if is_palindrome(num):
        print(num, end=" ")
        count += 1
    num += 1
if count == 0:
    print("Нет палиндромов")