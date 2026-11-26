print("7. Validação de faixa numérica")

def valida_faixa(a, b, c):
    if b <= a <= c:
        return True
    else:
        return False

print(valida_faixa(5, 1, 10))
print(valida_faixa(15, 1, 10))
print(valida_faixa(1, 1, 10))