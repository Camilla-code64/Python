print("11. Cálculo de fatorial")

def fatorial(n):
    if n == 0 or n ==1:
        return 1
    if n > 1:
        return n * fatorial(n - 1)

print(fatorial(5))
print(fatorial(0))