def palindromo(s):
    lista = list(s)
    if len(lista) == 1:
        return True
    if lista[0] == lista[-1]:
        lista.pop(0,-1)
        return palindromo(lista)
    else:
        return False

a = input().split()
print(palindromo(a))