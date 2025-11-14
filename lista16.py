def junta(l1, l2):
    if not l1:
        return l2
    if not l2:
        return l1
    if l1[-1] >= l2[-1]:
        l3 = junta(l1[:-1], l2) + [l1[-1]]  
        return l3
    if l2[-1] >= l1[-1]:
        l3 = junta(l2[:-1], l1) + [l2[-1]]
        return l3

a = list(map(int, input().split()))
b = list(map(int, input().split()))
print(junta(a, b))