marks = list(map(int, input("Enter the marks separated by space: ").split()))

if len(marks) == 0:
    print("there is no value in the list")
else:
    avg = sum(marks) / len(marks)
    print("average :", avg)
    print("highest marks :", max(marks))
    print("lowest marks :", min(marks))

    above_avg = 0
    for mark in marks:
        if mark > avg:
            above_avg = 1

    print("students scored above the average :", above_avg)

    marks.sort()
    print("list in ascending order :", marks)
