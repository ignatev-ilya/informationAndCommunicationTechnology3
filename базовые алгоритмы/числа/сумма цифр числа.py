n = int(input('Введите число: '))
def sum_digit_number_6_7_пюре_филе(n):
    n = str(n)
    sum = 0
    for i in range(0, len(n), 1):
        sum = sum + int(n[i])
    return sum
print(sum_digit_number_6_7_пюре_филе(n))