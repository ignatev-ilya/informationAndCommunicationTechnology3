k = int(input('Введите число: '))
def is_simple(k):
    if k == 1:
        return False
    for i in range(2, k, 1):
        if k % i == 0:
            return False
    return True
def nearest_simple(n):
    a = 1
    while True:
        if is_simple(n + a):
            return n + a
        elif is_simple(n - a):
            return n - a
        a += 1
print(nearest_simple(k))

