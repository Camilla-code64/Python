print("14. Potência recursiva")

def potencia(a, b):
    if b == 0:
        return 1
    if b > 0:
        return a * potencia(a, b- 1)

print(potencia(2, 3))
print(potencia(5, 0))