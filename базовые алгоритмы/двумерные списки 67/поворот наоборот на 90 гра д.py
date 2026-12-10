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
new_mas = [0]*3
for i in range(len(new_mas)):
    new_mas[i] = [0]*3
for i in range(3):
    for j in range(3):
        new_mas[i][j] = mas[2 - j][i]
        print('%3d' % new_mas[i][j], end=' ')
    print()