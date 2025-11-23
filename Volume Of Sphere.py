import math

def volume_sphere(r):
    return (4 * math.pi * r**3) / 3

r = int(input())
print(volume_sphere(r))
