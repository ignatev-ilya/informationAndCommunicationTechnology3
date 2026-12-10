def sum_nums(n):
    if n == 1:
        return 1
    else:
        return n + sum_nums(n-1)
print(sum_nums(5))