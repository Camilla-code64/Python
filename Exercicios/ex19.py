print("Maior elemento de uma lista")

def maior(lista):
    maior = lista[0]
    for n in lista:
        if n > maior:
            maior = n
    return maior

print(maior([3, 7, 2, 9, 4]))
print(maior([-5, -1, -10]))