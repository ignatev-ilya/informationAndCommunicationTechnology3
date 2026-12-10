k = int(input("Введите k: "))
b = int(input("Введите b: "))
x = int(input("Введите x: "))
y = int(input("Введите y: "))
print('Уравнение прямой: y =',k, 'x +',b)
print('Координаты точки: (',x, ';',y, ')')
def point_is_upper(k, b, x, y):
    y1 = k*x + b
    if y1 > y:
        return False
    else:
        return True
print(point_is_upper(k, b, x, y))