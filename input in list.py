s = input("enter the elements: ")
l = s.split()
print("the list is:", l)
print(len(l))

n = len(l)

p = list(map(int, input("enter the integer elements: ").strip().split()))[:n]
print("The integer list is:", p)

