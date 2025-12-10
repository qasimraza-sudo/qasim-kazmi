class calculater:
    def __init__(s, a, b):
        s.a = a
        s.b = b

    def add(s):
        return s.a + s.b

    def subtract(s):
        return s.a - s.b

    def multiply(s):
        return s.a * s.b

    def divide(s):
        if s.b != 0:
            return s.a / s.b
        else:
            return "Error! Division by zero."
        
calc = calculater(10, 5)
print("Addition:", calc.add())
print("Subtraction:", calc.subtract())
print("Multiplication:", calc.multiply())
print("Division:", calc.divide())
