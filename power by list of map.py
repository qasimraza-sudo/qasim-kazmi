p = list(map(int, input("Enter the numbers: ").strip().split()))

for i in range(len(p)):
    power = p[i] * p[i]
    print(power)
