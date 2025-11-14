def ocorrencias(lista, x):
    if not lista:
        return 0
    n = lista.pop()
    resultado = ocorrencias(lista, x)
    if n == x:
        resultado = resultado + 1
    return resultado


a = list(map(int, input().split()))
b = int(input())
print(ocorrencias(a, b))