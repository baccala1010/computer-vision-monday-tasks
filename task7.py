N = int(input())
digits = []

while N > 0:
    digits.append(N % 10)
    N //= 10

for i in range(len(digits), 0, -1):
    print(digits[i - 1], end=' ')
print()