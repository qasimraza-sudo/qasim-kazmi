students = []

student_num = int(input("How many students? "))

for _ in range(student_num):
    name = input("Student name: ")
    
    if name in students:
        students.remove(name)
        print(f"{name} removed (duplicate entry undone)")
    else:
        students.append(name)
        print(f"{name} added to attendance list")

if students:
    print("Current students marked present:", students)
else:
    print("No student marked as present.")

count = len(students)  

print(f"The final count is: {count}")



def add(name):
    if name not in students:
        students.append(name)
        print(f"{name} has been added to the list: {students}")
    else:
        print(f"{name} is already in the list.")

def remove(name):
    if name in students:
        students.remove(name)
        print(f"{name} has been removed from the list: {students}")
    else:
        print(f"{name} is not in the list.")

remove("aliain")

print("Current attendance:", students)

count = len(students)  

print(f"The final count is: {count}")

students.sort()
print("Sorted student list:")
for i in range(len(students)):
    print(f"{i+1}. {students[i]}")
