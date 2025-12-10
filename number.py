# Remove duplicates from a list of numbers, sort them in descending order, and count them
numbers = [1,2,2,3,4,4,5]
unique_numbers = []

for num in numbers:
    if num not in unique_numbers:
        unique_numbers.append(num)
print("Unique numbers:", unique_numbers)

unique_numbers.sort()
unique_numbers.reverse()
print("disandinding order unique numbers:", unique_numbers)

count = len(unique_numbers)
print("counted unique numbers :",count)
 



 #reverse name order
name = input("Enter your full name: ").split()

if len(name) == 1:
    print("Please enter at least a first name and a last name.")
else:
    for i in range(len(name)):
        name[i] = name[i].upper()
    name.reverse()
    print("Reversed name order:", " ".join(name))
