from random import randint
mas = [0]*3
for i in range(len(mas)):
    mas[i] = [0]*3
for i in range(3):
    for j in range(3):
        mas[i][j] = randint(1, 999)
        print('%3d' % mas[i][j], end = ' ')
    print()

lst = [0]* len(mas)
for i in range(len(mas)):
    lst[i] = max(mas[i])
print(lst)