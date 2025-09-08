position = 1
while True:
    number = int(input())
    if number == 0:
        break
    if position % 2 == 1:
        print(number)
    position += 1