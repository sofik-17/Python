def poliandrom(n):
    while n > 0:



a = int(input())
b = int(input())
count = 0
while a <= b:
    if poliandrom(a):
        print(a,end=" ")
        count += 1
    a += 1
