print("12. Contagem de vogais")

def conta_vogais(palavra):
    vogais = "aeiouAEIOU"
    contador = 1
    for letra in palavra:
        if letra in vogais:
            contador += 1
        return contador

    
print(conta_vogais("Python"))
print(conta_vogais("Unip"))