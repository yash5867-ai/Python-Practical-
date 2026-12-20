
def bill(cart, inventory):
    total = 0
    for item, qty in cart.items():
        price = inventory[item]["price"]
        total += price * qty
    discount = total * 0.10 if total >= 1000 else total * 0.05
    gst = (total - discount) * 0.18
    return total, discount, gst, total - discount + gst
