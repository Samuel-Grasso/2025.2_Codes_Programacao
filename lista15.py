def polinomio(coeficientes,x):
    if len(coeficientes) == 1:
        return coeficientes[0]
    resultado =  coeficientes[-1] + (x * polinomio(coeficientes[:-1], x))
    return resultado

a = list(map(int, input().split()))
b = int(input())
print(polinomio(a, b))