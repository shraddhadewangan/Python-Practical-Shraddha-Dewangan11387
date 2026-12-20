
# Name: Shraddha Dewangan
# Roll No: 11387
# Unit: 2
# Question No: 2.1

import math
from datetime import datetime
from billing_utils import generate_invoice

inventory = {
    "P101": {
        "name": "Notebook",
        "price": 80,
        "stock": 30,
        "category": "Stationery"
    },
    "P102": {
        "name": "Pen",
        "price": 20,
        "stock": 50,
        "category": "Stationery"
    },
    "P103": {
        "name": "Mouse",
        "price": 600,
        "stock": 15,
        "category": "Electronics"
    },
    "P104": {
        "name": "Bottle",
        "price": 250,
        "stock": 20,
        "category": "Home"
    }
}

promotional_items = {"Electronics", "Books"}

cart = []

print("===== STORE INVENTORY =====")

for code, item in inventory.items():
    print(code, item["name"], "Rs.", item["price"],
          "Stock:", item["stock"])

while True:
    code = input("\nEnter product code (DONE to finish): ").upper()

    if code == "DONE":
        break

    if code not in inventory:
        print("Invalid product code!")
        continue

    try:
        quantity = int(input("Enter quantity: "))

        if quantity <= 0:
            print("Quantity must be positive.")
            continue

        if quantity > inventory[code]["stock"]:
            print("Insufficient stock!")
            continue

        cart.append((code, quantity))
        inventory[code]["stock"] -= quantity

        print("Product added successfully.")

    except ValueError:
        print("Enter a valid quantity.")

if cart:
    subtotal, discount, gst, total, categories = generate_invoice(
        cart, inventory
    )

    print("\n========== TAX INVOICE ==========")
    print("Date:", datetime.now())

    for code, quantity in cart:
        item = inventory[code]
        print(item["name"], "x", quantity,
              "=", item["price"] * quantity)

    print("---------------------------------")
    print("Subtotal: Rs.", round(subtotal, 2))
    print("Discount: Rs.", round(discount, 2))
    print("GST (18%): Rs.", round(gst, 2))
    print("Grand Total: Rs.", round(total, 2))
    print("Rounded Total:", math.ceil(total))

    print("Purchased Categories:", categories)
    print("Promotional Matches:", categories & promotional_items)

    print("=================================")
else:
    print("Cart is empty!")
