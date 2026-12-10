from random import randint
mas = [0]*3
for i in range(len(mas)):
    mas[i] = [0]*3
for i in range(3):
    for j in range(3):
        mas[i][j] = randint(1, 999)
        print('%3d' % mas[i][j], end = ' ')
    print()
print()
mas_2 = [0]*3
for i in range(len(mas_2)):
    mas_2[i] = [0]*3
for i in range(3):
    for j in range(3):
        mas_2[i][j] = mas[j][i]
        print('%3d' % mas_2[i][j], end = ' ')
    print()
# i --- строка, j --- столбец
print()
