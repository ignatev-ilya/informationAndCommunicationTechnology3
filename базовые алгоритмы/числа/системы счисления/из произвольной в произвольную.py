n = int(input('Введите чилсо: '))
base = int(input('Введите основание системы счисления: '))
base_final = int(input('Введите основание системы счисления, в которую хотите перевести: '))
def from_10_to_random(a):
    num_rand = ''
    if a != 0 and a != 1:
        while a >= 2:
            if a % 2 == 0:
                num_rand = num_rand + '0'
            else:
                num_rand = num_rand + '1'
            a = a // 2
            if a == 1:
                num_rand = num_rand + '1'
    elif a == 0:
        num_rand = '0'
    elif a == 1:
        num_rand = '1'
    return num_rand[::-1]

def trans_system(n):
    n = str(n)
    n_dec = int(n, base)
