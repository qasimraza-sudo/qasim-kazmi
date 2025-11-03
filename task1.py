# task # 01  
def me(name , age ,favourite_programming_language):
    print("My name is " + name)
    print("My age is " + str(age))
    print("My favourite programming language is " + favourite_programming_language)
me(name="Qasim Kazmi", age=20, favourite_programming_language="Python")


# task # 02
print(type("Qasim Kazmi"), type(20), type(False), type(5.6), type([1, 2, 3]), type((1, 2, 3)), type({"name": "Qasim", "age": 20}))


# task # 03
n = float(10.0)
n = int(n)
print(type(n))

# task # 04
a = 50  
b = 20

a = a + b
b = a - b
a = a - b

print(" a : ", a)
print(" b : ", b)

# task # 05
name = input("Enter your name: ")
print("Hello, " + name + "! Welcome to python .")

# task # 06

base = float(input("Enter the base of the triangle: "))
height = float(input("Enter the height of the triangle: "))
area = 1 / 2 * base * height
print("Area of triangle is : ", area)

# task # 07
total_marks = float(input("Enter total marks: "))
marks_obtained = float(input("Enter marks obtained: "))
percentage = (marks_obtained / total_marks) * 100
print("Percentage: ", percentage, "%")

# task # 08
celsius = float(input("Enter temperature in Celsius: "))
fahrenheit = (celsius * 9/5) + 32
print("Temperature in Fahrenheit: ", fahrenheit)

# task # 09
number = int(input("Enter a number: "))
print(number * number)
number = int(input("Enter a number: "))
print(number * number * number)

# task # 10
w = input("Enter a word: ").lower()

vowels = 0
consonants = 0

for i in w:
    if i in "aeiou":
        vowels += 1
        print(i, "is a vowel")
    elif i in "bcdfghjklmnpqrstvwxyz":
        consonants += 1
        print(i, "is a consonant")

print("Total vowels:", vowels)
print("Total consonants:", consonants)

# task # 11
sentence = input("Enter a sentence: ")
reverse = reversed(sentence)
print("".join(reverse))

# task # 12
word = input("Enter a word: ")
if word == word[::-1]:
    print(f"{word} is a palindrome")
else:
    print(f"{word} is not a palindrome")
# task # 13
sentence = input("Enter a sentence: ")
words = sentence.replace(" ","_")
print("sentence with underscores :", words)

# task # 14
sentence = input("Enter a sentence: ")
word = input("Enter the word to find: ")

count = sentence.split().count(word)
print(f"The word '{word}' appears {count} times.")

# task # 15
for i in range(1, 11):
    print(i)

# task # 16

m = int(input("enter the table number: "))
n = int(input("how many time: "))
for i in range(1, n+1):
    print(f"{m} * {i} = {m*i}")

# task # 17
num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))
print(num1 + num2)

# task # 18
# even and odd number 1 to 50 
for i in range(1, 51):
    if i % 2 == 0:
        print(i, "is even")
    else:
        print(i, "is odd")

# task # 19
def f(a, b, c):
    if c == 0:
        return
    elif c > 0:
        print(a)
        f(b, a + b, c - 1)

f(0, 1, 10)

# task # 20
#check the prime and not prime number by function
def prime(num):
    if num > 1:
        for i in range(2, num):
            if (num % i) == 0:
                print(num, "is not a prime number")
                break
        else:
            print(num, "is a prime number")
    else:
        print(num, "is not a prime number")
number = int(input("enter the number :"))
prime(number)

# task # 21