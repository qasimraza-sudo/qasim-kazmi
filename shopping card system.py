shop = []

def view_products():
    if not shop:
        print("No products in the shop.\n")
        return
    for item in shop:
        print(f"Name: {item['name']}, Price: {item['price']}, Quantity: {item['quantity']}")
    print()

def add_product():
    name = input("Enter the name of product: ")
    price = float(input("Enter the price of product: "))
    quantity = int(input("Enter the quantity of the product: "))

    product = {
        "name": name,
        "price": price,
        "quantity": quantity
    }
    shop.append(product)
    print("Product added successfully!\n")

def remove_product():
    name = input("Enter the name of product to remove: ")
    for item in shop:
        if item['name'].lower() == name.lower():
            shop.remove(item)
            print("Product removed successfully!\n")
            return
    print("Product not found.\n")

def total_amount():
    total = sum(item["price"] * item["quantity"] for item in shop)
    print(f"Total amount: {total}\n")

def discounted_price():
    total = sum(item["price"] * item["quantity"] for item in shop)
    discount = total * 0.1
    discounted_total = total - discount
    print(f"Discounted amount (10% off): {discounted_total}\n")

while True:
    print("1. View Products")
    print("2. Add Product")
    print("3. Remove Product")
    print("4. Total Amount")
    print("5. Discounted Price")
    print("6. Exit")

    choice = input("Enter your choice (1/2/3/4/5/6): ")

    if choice == '1':
        view_products()
    elif choice == '2':
        add_product()
    elif choice == '3':
        remove_product()
    elif choice == '4':
        total_amount()
    elif choice == '5':
        discounted_price()
    elif choice == '6':
        print("Exiting program. Goodbye!")
        break
    else:
        print("Invalid choice.\n")

