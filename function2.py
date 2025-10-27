def calculate_total(price, tax, discount):
    tax_amount = price * tax / 100
    total = price + tax_amount - discount
    return total

prices = input("Enter item prices (comma separated): ").split(",")
tax = float(input("Enter tax %: "))
discount = float(input("Enter discount: "))

for p in prices:
    price = float(p)
    result = calculate_total(price, tax, discount)
    print(result)
