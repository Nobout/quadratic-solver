import math

def solve(a, b, c):
    discriminant = b**2 - 4 * a * c
    if discriminant == 0:
        x = -b / (2 * a)
        return (x,)
    sqrt_d = math.sqrt(discriminant)
    x1 = (-b - sqrt_d) / (2 * a)
    x2 = (-b + sqrt_d) / (2 * a)
    return (x1, x2)