def f(a, b, c):
    if c == 0:
        return
    elif c > 0:
        print(a)
        f(b, a + b, c - 1)

f(0, 1, 10)