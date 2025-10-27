def add(num1 : int, num2 : int) -> int:
    num3 = num1 + num2
    return num3

num1,num2 = 5,15
ans = add(num1,num2)
print(f"The addition of {num1} and {num2} is {ans}")


def subtract(num4 : int , num5 : int ) -> int:
    num6 = num4 - num5
    return num6
num4,num5 = 25,10
ans = subtract(num4,num5)
print(f"The subtraction of {num4} and {num5} is {ans}")

def evenodd(x):
    if x % 2 == 0:
        return "Even"
    else:
        return "Odd"
    
evenodd(7)
evenodd(12)
evenodd(0)
print(evenodd(7))
print(evenodd(12))
print(evenodd(0))

def default(x , y=5):
    print("x : ", x)
    print("y : ", y)

default(10)
default(10,20)

def student(firstname, lastname):
    print(firstname , lastname)

student(lastname = "Kazmi", firstname = "Qasim")
student( firstname = "qamar e bani hashim" , lastname = "school")
student("minam" , "zehra")
def my(name , age):
    print("Hi my Name is : ", name)
    print("My Age is : ", age)

my("Qasim Kazmi" , 20)
my(age = 20 , name = "Qasim Kazmi")



