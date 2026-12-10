str1 = input('Введите строку: ')
str2 = input('Введите строку: ')
def number_of_entries(str1, str2):
    str1 = list(str1)
    str2 = list(str2)
    count = 0
    for i in range(0, len(str1)-len(str2)+1, 1):
        srez = str1[i:len(str2)+i:1]
        if srez == str2:
            count += 1
    return count
print(number_of_entries(str1, str2))