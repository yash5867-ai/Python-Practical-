
import billing_utils
from datetime import datetime
import math

inventory = {
    "Laptop": {"name": "Laptop", "price": 50000, "stock": 5, "category": "Electronics"},
    "Mouse": {"name": "Mouse", "price": 500, "stock": 10, "category": "Electronics"},
    "Book": {"name": "Book", "price": 200, "stock": 20, "category": "Education"}
}

cart = {}
while True:
    print("\n1. Add Item  2. Bill  3. Exit")
    ch = input("Choice: ")

    if ch == "1":
        item = input("Item: ").title()
        if item in inventory:
            qty = int(input("Quantity: "))
            if 0 < qty <= inventory[item]["stock"]:
                cart[item] = cart.get(item, 0) + qty
                inventory[item]["stock"] -= qty
                print("Added")
            else:
                print("Invalid quantity")
        else:
            print("Item not found")

    elif ch == "2":
        total, discount, gst, final = billing_utils.bill(cart, inventory)
        print("\n----- INVOICE -----")
        print("Date:", datetime.now())
        print("Cart:", cart)
        print("Total:", total)
        print("Discount:", discount)
        print("GST:", gst)
        print("Final Amount:", final)

    elif ch == "3":
        break
    else:
        print("Invalid choice")
