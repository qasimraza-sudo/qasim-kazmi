marks = list(map(int, input("Enter the marks separated by space: ").split()))

avg = sum(marks) / len(marks)    
print("average :", avg)
print("highest marks :", max(marks))
print("lowest marks :", min(marks))
    
above_avg = 0
for mark in marks:
    if mark > avg:
        above_avg += 1
print("students scored above average :", above_avg)

marks.sort()
print("marks in ascending order :", marks)
