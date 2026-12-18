import math

def solve(a, b, c):
    discriminant = b**2 - 4 * a * c
    sqrt_d = math.sqrt(discriminant)
    x1 = (-b - sqrt_d) / (2 * a)
    x2 = (-b + sqrt_d) / (2 * a)
    return (x1, x2)
