def compute_hcf(x, y):
    while (y):
        x, y = y, x % y
    return x
n = int(input("enter the first number : "))
m = int(input("enter the second number : "))

hcf = compute_hcf(n, m)

print("The HCF is", hcf)