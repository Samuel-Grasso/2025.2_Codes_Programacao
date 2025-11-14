def primos(lista):
    if not lista:
        return []
    n = lista.pop()
    resultado = primos(lista)
    if divisores(n, n) <= 2:
        resultado.append(n)

    return resultado


def divisores(d, n):
    if d == 0:
        return 0
    if n % d == 0:
        return 1 + divisores(d - 1, n)
    return divisores(d - 1, n)


a = list(map(int, input().split()))
print(primos(a))