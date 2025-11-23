import math

def pythagoras(a, b):
    return math.sqrt(a*a + b*b)

a, b = map(int, input().split())
print(pythagoras(a, b))
