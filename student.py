students = []   

def add_student():
    name = input("Enter your name: ")
    roll = int(input("Enter your roll no: "))
    marks = float(input("Enter your marks: "))
    grade = input("Enter your grade: ")

    student = {
        "name": name,
        "roll no": roll,
        "marks": marks,
        "grade": grade
    }
    students.append(student)
    print("Student added successfully!\n")


def view_students():
    if not students:
        print("No students to view.\n")
        return
    for study in students:
        print(f"Name: {study['name']}, Roll No: {study['roll no']}, Marks: {study['marks']}, Grade: {study['grade']}")
    print()


def search_student():
    roll_no = int(input("Enter roll no to search: "))
    for study in students:
        if study['roll no'] == roll_no:
            print(f" Found: Name: {study['name']}, Marks: {study['marks']}, Grade: {study['grade']}\n")
            return
    print(" Student not found.\n")
def remove_student():
    roll_no = int(input("Enter roll no to remove: "))
    for study in students:
        if study['roll no'] == roll_no:
            students.remove(study)
            print(" Student removed successfully!\n")
            return
    print(" Student not found.\n")

while True:
    print("1. Add Student")
    print("2. View All Students")
    print("3. Search Student")
    print("4. Remove Student")
    print("5. Exit")
    
    choice = input("Enter your choice (1-5): ")

    if choice == "1":
        add_student()
    elif choice == "2":
        view_students()
    elif choice == "3":
        search_student()
    elif choice == "4":
        remove_student()
    elif choice == "5":
        print("Exiting the program. Goodbye!")
        break
    else:
        print("Invalid choice. Please try again.\n")