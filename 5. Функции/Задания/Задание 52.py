def is_prime(n):

    for i in range(2, n):
        if n % i == 0:



n = int(input())
count = 0
num = 2
while count < n:
    if is_prime(num) == num:
        print(num,end=" ")
        count += 1
    num += 1