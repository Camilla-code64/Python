def palindromo(n):
    if n == n[::-1]:
        return True
    else:
        return False

print(palindromo("arara"))
print(palindromo("python"))