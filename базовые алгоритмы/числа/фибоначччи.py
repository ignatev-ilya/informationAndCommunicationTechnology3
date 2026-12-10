n = int(input('ВВЕДИТЕ натуральное ЧИСЛО: '))
def Fibonacci(n):
    if n == 1 or n == 2:
        return 1
    else:
        a = 1
        b = 1
        for i in range(3, n, 1):
            i = a + b
            a += b
            a,b = b,a
        return a + b
print(Fibonacci(n))
