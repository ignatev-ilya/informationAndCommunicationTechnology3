from random import randint
mas = [0]*20
for i in range(len(mas)):
    mas[i] = [0]*20
print(mas)
mas[0][1] = 1
print(mas)
for i in range(20):
    for j in range(20):
        mas[i][j] = randint(67, 67)
        print('%6d' % mas[i][j], end = ' ')
    print()