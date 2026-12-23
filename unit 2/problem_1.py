# Pratish patel (RU-25-11002)
import builling_utils
import math
import datetime

# Store Inventory
inventory = {
    "P1": {"name": "Laptop", "price": 40000, "stock": 5, "category": "Electronics"},
    "P2": {"name": "Mouse", "price": 500, "stock": 20, "category": "Electronics"},
    "P3": {"name": "Bag", "price": 1000, "stock": 10, "category": "Accessories"},
    "P4": {"name": "Shoes", "price": 2000, "stock": 8, "category": "Fashion"}
}

# Promotional categories
promo = {"Electronics", "Fashion"}

# Shopping cart
cart = []

purchased_categories = set()

while True:

    print("\n===== RETAIL STORE =====")
    print("1. Show Products")
    print("2. Add to Cart")
    print("3. Generate Bill")
    print("4. Exit")

    choice = int(input("Enter choice: "))

    if choice == 1:

        print("\nAvailable Products:")

        for code, item in inventory.items():
            print(code, item["name"],
                  "Price:", item["price"],
                  "Stock:", item["stock"])

    elif choice == 2:

        code = input("Enter product code: ").upper()

        if code not in inventory:
            print("Product not found!")
            continue

        qty = int(input("Enter quantity: "))

        if qty <= 0:
            print("Invalid quantity!")
            continue

        if qty > inventory[code]["stock"]:
            print("Insufficient stock!")
            continue

        cart.append((code, qty))

        inventory[code]["stock"] -= qty

        purchased_categories.add(inventory[code]["category"])

        print("Product added to cart!")

    elif choice == 3:

        if len(cart) == 0:
            print("Cart is empty!")
            continue

        # Set operations
        print("\nPurchased Categories:", purchased_categories)

        print("Promotional Categories:", promo)

        print("Eligible Categories:",
              purchased_categories.intersection(promo))

        print("Other Categories:",
              purchased_categories.difference(promo))

        # Current date and time
        now = datetime.datetime.now()

        print("\nDate and Time:", now.strftime("%d-%m-%Y %H:%M:%S"))

        # Generate invoice
        builling_utils.print_invoice(cart, inventory)

        cart.clear()
        purchased_categories.clear()

    elif choice == 4:

        print("Thank you for shopping!")
        break

    else:
        print("Invalid choice!")