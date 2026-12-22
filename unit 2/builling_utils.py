
# Function to calculate discount
def calculate_discount(amount):

    if amount >= 5000:
        discount = amount * 0.15

    elif amount >= 2000:
        discount = amount * 0.10

    elif amount >= 1000:
        discount = amount * 0.05

    else:
        discount = 0

    return discount


# Function to calculate GST
def calculate_gst(amount):
    return amount * 0.18


# Function to generate invoice
def print_invoice(cart, inventory):

    print("\n========== INVOICE ==========")

    total = 0

    for code, qty in cart:

        item = inventory[code]

        price = item["price"]
        amount = price * qty

        print(item["name"], "x", qty, "=", amount)

        total += amount

    discount = calculate_discount(total)

    after_discount = total - discount

    gst = calculate_gst(after_discount)

    final_amount = after_discount + gst

    print("-----------------------------")
    print("Total Amount:", total)
    print("Discount:", discount)
    print("GST:", gst)
    print("Final Amount:", final_amount)