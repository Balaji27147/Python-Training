s = {"laptop": 5, "mouse": 10, "keyboard": 0}
order = ["laptop", "keyboard", "headset"]
for i in order:
    if i in s and s[i] > 0:
        print(i, ": Order placed")
        s[i] -= 1
    elif i in s and s[i] == 0:
        print(i, ": Out of stock")
    else:
        print(i, ": Item not found")
print("Updated stock:", s)
n 