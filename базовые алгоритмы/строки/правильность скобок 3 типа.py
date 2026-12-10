string = input('Введите строку с любыми скобками: ')
def right_parentheses_3(string):
    count1 = count2 = count3 = count4 = count6 = count7 = 0
    for i in range(0, len(string), 1):
        if string[i] == '(':
            count1 += 1
        elif string[i] == ')':
            count2 += 1
        elif string[i] == '[':
            count3 += 1
        elif string[i] == ']':
            count4 += 1
        elif string[i] == '{':
            count6 += 1
        elif string[i] == '}':
            count7 += 1
    if count1 == count2 and count3 == count4 and count6 == count7:
        return True
    else:
        return False
print(right_parentheses_3(string))
