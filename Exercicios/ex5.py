print("5. Soma recursiva")

def soma_recursiva(n):
    if n ==1:
        return 1
    if n > 1:
        return n + soma_recursiva(n - 1)

print(soma_recursiva(5))
print(soma_recursiva(1))