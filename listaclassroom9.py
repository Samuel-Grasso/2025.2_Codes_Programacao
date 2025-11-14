def soma_pares(lista):
    indice = len(lista) - 1
    def percorrer(lista, indice):
        if indice < 0:
            return 0
        if lista[indice] % 2 == 0:
            return lista[indice] + percorrer(lista, indice - 1)
        return percorrer(lista, indice - 1)
    return percorrer(lista, indice)
a = list(map(int, input().split()))
print(soma_pares(a))