def square(number):
    return number ** 2
result = square(4)
print(result)   

def multiply(a, b):
    return a * b
result = multiply(3, 5)
print(result)

def f():
    s = "Hello World!"
    def f1():
        print(s)
    f1()
f()


def factorial(n):
    if n < 0:
        return "error"
    elif n == 0 :
        return  1
    else:
        return n * factorial(n - 1)
    
result = factorial(6)
print(result)