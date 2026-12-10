a = int(input('Введите число в десятичной системе счисления: '))
def from_10_to_2(a):
    num_2 = ''
    if a != 0 and a != 1:
        while a >= 2:
            if a % 2 == 0:
                num_2 = num_2 + '0'
            else:
                num_2 = num_2 + '1'
            a = a // 2
            if a == 1:
                num_2 = num_2 + '1'
    elif a == 0:
        num_2 = '0'
    elif a == 1:
        num_2 = '1'
    return num_2[::-1]
print(from_10_to_2(a))