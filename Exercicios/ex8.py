print("8. Contagem de ocorrências em lista")

def conta_ocorrencias(lista, elemento):
    if elemento in lista:
        return lista.count(elemento)
    else:
        return 0

print(conta_ocorrencias([1, 2, 3, 2, 4, 2], 2))
print(conta_ocorrencias([5, 6, 7], 1))