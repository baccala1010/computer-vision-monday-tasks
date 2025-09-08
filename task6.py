N = int(input())

while N > 0:
    print(N % 10, end=' ')
    N //= 10
print()