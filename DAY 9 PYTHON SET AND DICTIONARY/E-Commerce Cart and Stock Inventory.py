inventory = {"laptop": 5, "mouse": 10, "keyboard": 0}
products = ["laptop", "keyboard", "headset"]

for product in products:
    if product not in inventory:
        print(product + ": Product Not Found")
    elif inventory[product] == 0:
        print(product + ": Out of Stock")
    else:
        inventory[product] -= 1
        print(product + ": Order Confirmed")
print("Updated Stock:", inventory)
