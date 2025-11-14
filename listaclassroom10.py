def ordenada(lista):
    indice = len(lista) - 1
    def percorrer(lista, indice):
        if indice < 2:
            return True
        if lista[indice] >= lista[indice - 1] and lista[indice - 1] < lista[indice - 2]:
            return False
        if lista[indice] <= lista[indice - 1] and lista[indice - 1] > lista[indice - 2]:
            return False
        return percorrer(lista, indice - 1)
    return percorrer(lista, indice)
a = list(map(int, input().split()))
print(ordenada(a))