students = []

student_num = int(input("How many actions? "))

for _ in range(student_num):
    action = input("Add or Remove student? (add/remove): ").strip().lower()
    name = input("Student name: ").strip()

    if action == "add":
        if name not in students:
            students.append(name)
            print(f"{name} added to the attendance list.")
        else:
            print(f"{name} is already in the attendance list.")
    elif action == "remove":
        if name in students:
            students.remove(name)
            print(f"{name} removed from the attendance list.")
        else:
            print(f"{name} was not found in the attendance list.")
    else:
        print("Invalid action. Please type 'add' or 'remove'.")

    if students:
        print("Current attendance list:", students)
    else:
        print("No students are currently marked as present.")

print(f"\nFinal attendance count: {len(students)}")
print("Final attendance list:")
for i, student in enumerate(sorted(students), start=1):
    print(f"{i}. {student}")
