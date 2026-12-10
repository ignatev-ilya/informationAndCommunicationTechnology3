string = input('Введите строку с круглыми скобками: ')
def right_parentheses(string):
    count1 = 0
    count2 = 0
    string = list(string)
    for i in range(0, len(string), 1):
        if string[i] == '(':
            count1 += 1
        elif string[i] == ')':
            count2 += 1
    if count1 == count2:
        return True
    else:
        return False
print(right_parentheses(string))
