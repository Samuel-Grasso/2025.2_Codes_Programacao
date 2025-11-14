def inverter_lista(lista):
    if not lista:
        return []
    return [lista[-1]] + inverter_lista(lista[:-1])

a = list(map(int, input().split()))
print(inverter_lista(a))