import math

def perfect_square(a):
    r = int(math.sqrt(a))
    if r * r == a:
        return r
    return -1

a = int(input())
print(perfect_square(a))
