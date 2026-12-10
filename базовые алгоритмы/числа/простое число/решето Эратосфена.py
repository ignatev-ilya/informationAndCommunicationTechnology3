n = int(input('Введите число: '))
def resheto(n):
    lst = [True] * n
    lst[0] = lst[1] = False
    for k in range(2, n):
        if lst[k]:
            for i in range(2*k, n, k):
                lst[i] = False
    return lst
lst = resheto(n)
for i in range(0, n, 1):
    print(i, '==', 'простое (ничего, эх)' if lst[i] else 'составное (пюре филе 67 Е.М.О.Чепилка)')