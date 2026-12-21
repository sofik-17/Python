def phib(n):
    if n == 0:
        return 0
    if n <= 2:
        return 1
    else:
        return phib(n - 1) + phib(n - 2)


n = int(input())
print(phib(n))