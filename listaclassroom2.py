def conta_divisores(n):
    d = n
    def divisores(d,n):
        if d == 0:
            return 0
        if n % d == 0:
            return 1 + divisores(d - 1, n)
        return divisores(d - 1, n)
    if divisores(d, n) <= 2:
        return True
    return False
a = int(input())
print(conta_divisores(a))