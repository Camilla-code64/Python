print("16. Cálculo de desconto")

def aplica_desconto(valor, desconto):
    return valor * (1 - desconto / 100)

print(aplica_desconto(100, 10))
print(aplica_desconto(250, 20))