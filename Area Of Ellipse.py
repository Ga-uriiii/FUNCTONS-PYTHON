import math

def area_ellipse(a, b):
    return math.pi * a * b

a, b = map(int, input().split())
print(area_ellipse(a, b))
