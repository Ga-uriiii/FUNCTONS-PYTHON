def square_range(x, y):
    for i in range(x, y + 1):
        print(i * i, end=" ")

x, y = map(int, input().split())
square_range(x, y)
