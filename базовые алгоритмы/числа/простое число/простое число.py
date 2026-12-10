k = int(input('Введите число: '))
def is_simple(k):
    if k == 1:
        return False
    for i in range(2, k, 1):
        if k % i == 0:
            return False
    return True
print(is_simple(k))