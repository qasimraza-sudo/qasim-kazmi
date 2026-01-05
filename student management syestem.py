import csv

filename = "students.csv"
fields = ["Name", "Course", "Student ID", "Grade"]

students = []
num = int(input("How many students do you want to enter? "))

for _ in range(num):
    name = input("Enter student name: ")
    student_id = input("Enter student ID: ")
    course = input("Enter course: ")
    
    while True:
        grade = input("Enter grade (A, B, C, D, F): ").upper()
        if grade in ["A", "B", "C", "D", "F"]:
            break
        print("Invalid grade! Try again.")
    
    students.append({
        "Name": name,
        "Course": course,
        "Student ID": student_id,
        "Grade": grade
    })

with open(filename, 'w', newline='') as csvfile:
    writer = csv.DictWriter(csvfile, fieldnames=fields)
    writer.writeheader()
    writer.writerows(students)

print("\nStudent data saved to CSV.")

with open(filename, 'r') as csvfile:
    reader = csv.DictReader(csvfile)
    for row in reader:
        print(f"Name: {row['Name']}, Course: {row['Course']}, Student ID: {row['Student ID']}, Grade: {row['Grade']}")
