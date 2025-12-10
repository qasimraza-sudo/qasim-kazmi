student = []


n = int(input("Enter number of students: "))
total_marks = 500
    
results = []
def grade(score: int) -> str:
    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    elif score >= 60:
        return "D"
    else:
        return "F"
    

for i in range(1, n + 1):
    name = input(f"Student {i} name: ")
    print(name)
    obt_marks = int(input("enter the obtained marks of the student : "))
    score = obt_marks/total_marks*100
    print(score)
    g = grade(score)
    attendence = int(input("enter the attendence of student out of 70 : "))
    if attendence < 70 :
        print("low attendence ")
    else :
        print("your attendence is good")

    results.append((name, score, grade(score),attendence))
    

print(results)






    