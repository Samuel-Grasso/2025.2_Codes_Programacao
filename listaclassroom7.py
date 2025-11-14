def divisores(d, n):
    lista = []
    if d == 0:
        return lista
    if n % d == 0:
        lista.append(d)
    return lista + divisores(d - 1, n)
a, b = map(int, input().split())
print(divisores(a, b))