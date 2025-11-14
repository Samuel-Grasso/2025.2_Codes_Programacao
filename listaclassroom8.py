def indice_do_maior(lista):
    indice = 0
    maior_valor = lista[0]
    def auxiliar(lista, maior, indice):
        if indice == len(lista):
            return maior
        if lista[indice] > maior:
            maior = lista[indice]
        return auxiliar(lista, maior, indice + 1) if indice + 1 < len(lista) else maior
    maior_valor = auxiliar(lista, maior_valor, indice)
    maior_indice = lista.index(maior_valor)
    return maior_indice
a = list(map(int, input().split()))
print(indice_do_maior(a))