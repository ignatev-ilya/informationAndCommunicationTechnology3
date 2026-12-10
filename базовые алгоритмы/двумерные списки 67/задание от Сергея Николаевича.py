from random import randint
a = randint(3, 15)
b = randint(3, 15)
def list_of_maxs(a, b):
    mas = [0] * a
    for i in range(len(mas)):
        mas[i] = [0] * b
    for i in range(a):
        for j in range(b):
            mas[i][j] = randint(1, 999)
            print('%3d' % mas[i][j], end=' ')
        print()
    max_lst = [0]*a
    for i in range(a):
        maksik = mas[i][0]
        for j in range(b):
            if mas[i][j] > maksik:
                maksik = mas[i][j]
            max_lst[i] = maksik
    return max_lst
print(list_of_maxs(a, b))