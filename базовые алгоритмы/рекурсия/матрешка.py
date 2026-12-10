def matreshka(n):
    if n == 1:
        print("матрешечка")
    else:
        print("Верх матрешки", n)
        matreshka(n-1)
        print("НИЗ МАТРЕШКИ", n)
matreshka(5)