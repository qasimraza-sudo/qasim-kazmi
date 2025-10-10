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

n = int(input("Enter number of students: "))
results = []

for i in range(1, n + 1):
    name = input(f"Student {i} name: ")
    print(name)
    score = int(input(f"enter {i} student score: "))
    print(score)
    g = grade(score)
    results.append((name, score, grade(score)))

print(results)