a = 1
try:
    b = int(input("Enter a number: "))
    a = a / b
    print("success:", a)
except ZeroDivisionError:
    print("division by zero is not allowed")

except ValueError:
    print("invalid input, please enter a valid integer")

except:
    print("something went wrong")

else:
    print("success a =", a)
finally:
    print("proccessing  completed")


def safe_divide(numerator, denominator):
    try:
        result = numerator / denominator
    except ZeroDivisionError:
        return "Error: Division by zero is not allowed."
    else:
        return result

num = float(input("Enter the numerator: "))
den = float(input("Enter the denominator: "))
print(safe_divide(num, den))

#imagen you have a number and want to calculate its square root to do this you need to create a function and give this function a number,"number1 the function should generate the square root value if you provide a postive integer or float value as input however, the function should be clever enough to detect the mistake if you enter a negative number

def calculate_square_root(number1):
    try:
        if number1 < 0:
            raise ValueError("Cannot calculate square root of a negative number.")
        else:
            return number1 ** 0.5
    except ValueError as ve:
        return str(ve)
num1 = float(input("Enter a number to calculate its square root: "))
print(calculate_square_root(num1))

#imagen you have a number and want to perform a complex mathematical task. the calculationrequires dividing the number of the input argument"num"by the difference between "num" and 5 and the result  has to be storedin a variable called "result". you have to define a function so that it can perform that complex calculation the function should handle any potential errors that occurs during the calculation process to do this you can use try except block if any exception occurs during the calculation the function should return a meaningful error message instead of crashing

def complex_calculation(num):
    try:
        result = num / (num - 5)
        return result
    except ZeroDivisionError:
        return "Error: Division by zero occurred in the calculation."
    except Exception as e:
        return f"An unexpected error occurred: {str(e)}"
    
def withdraw(balance, amount):
    try:
        if amount > balance:
            raise ValueError("Insufficient funds for this withdrawal.")
        balance -= amount
        return balance
    except ValueError as ve:
        return str(ve)
    
def operator(a, b, op):
    try:
        if op == '+':
            return a + b
        elif op == '-':
            return a - b
        elif op == '*':
            return a * b
        elif op == '/':
            return a / b
        else:
            return "Invalid operator!"
    except ZeroDivisionError:
        return "Error: Cannot divide by zero!"
    except Exception as e:
        return f"Error: {e}"

try:
    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))
    op = input("Enter operator (+, -, *, /): ")

    result = operator(num1, num2, op)
    print("Result:", result)
except ValueError:
    print("Error: Please enter valid numbers!")

def convert_to_integers(values):
    result = []
    for v in values:
        try:
            result.append(int(v))
        except ValueError:
            # Skip invalid values
            continue
    return result

# Example:
data = ["10", "20.5", "abc", "30", "5x", "40"]
converted = convert_to_integers(data)
print(converted)  # Output: [10, 20, 30, 40]
