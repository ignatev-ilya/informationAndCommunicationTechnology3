a = int(input('Введите число: '))
def is_simple(k):
    if k == 1:
        return False
    for i in range(2, k, 1):
        if k % i == 0:
            return False
    return True
def simple_multipliers(a):
    lst = []
    for i in range(1, a+1, 1):
        if a % i == 0 and is_simple(i):
            lst.append(i)
    return lst
print(simple_multipliers(a))