def to_bin(n):
    if n > 1:
        to_bin(n // 2)
    print(n % 2, end="")


N = int(input())
to_bin(N)
