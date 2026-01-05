import random

fragments = ["py" , "tho" , "npro" , "gram" , "ming" ]
word = "".join(fragments)
print(word)
print(word[2:10])
print(len(word))
# Shuffle the fragments to form the word "pythonprogramming"
word = "".join(fragments)
random.shuffle(fragments)
word = "".join(fragments)
print(word)

record = "STU|Steamupqbhs|AGE:22|GPA=3.44|DEPT-CS|CGPA-3.51|SEM-07|Hours=15|Roll:3"
name = record.split("|")[1]
age = record.split("|")[2].split(":")[1]
gpa = record.split("|")[3].split("=")[1]
dept = record.split("|")[4].split("-")[1]
cgpa = record.split("|")[5].split("-")[1]
sem = record.split("|")[6].split("-")[1]
hours = record.split("|")[7].split("=")[1]
roll = (record.split("|")[8].split(":")[1])
type_conversion = float(gpa)
percentage = type_conversion / 4 * 100

print("name\t\t\t: " , name)
print("age \t\t\t: " , age)
print("gpa \t\t\t: " , gpa)
print("department \t\t: " , dept )
print("CGPA \t\t\t: " , cgpa)
print("semester \t\t: " , sem)
print("credit hours \t\t: " , hours)
print("roll number \t\t: " , roll)
print("percentage \t\t: " , percentage)

