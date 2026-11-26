def maior(a, b, c):
    if a >= b and a >= c:
        return a
    elif b >= a and b >= c:
        return b
    else:
        return c

print(maior(3, 9, 5))
print(maior(10, 2, 8))
print(maior(4, 4, 4))