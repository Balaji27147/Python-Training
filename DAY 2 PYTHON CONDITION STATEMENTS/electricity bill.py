cur = int(input("enter the current reading:"))
pre = int(input("enter the previous reading:"))
x = cur - pre
print("Units consumed:", x)
ebid = int(input("enter the electricity bill id:"))
category = input("enter the category of the user:")
print("the electricity bill id is:", ebid)
if category == "domestic":
    if x <= 200:
        print("domestic: 0 cost")
    elif x <= 500:
        print("domestic (7 per unit):", x * 7)
    elif x <= 1000:
        print("domestic (10 per unit):", x * 10)
    elif x > 1000:
        print("domestic (15 per unit):", x * 15)
elif category == "business":
    amount = x * 10
    print("total (25% from amount):", amount + (amount * 25 / 100))
elif category == "industry":
    amount = x * 10
    print("total (40% from amount):", amount + (amount * 40 / 100))
else:
    print("invalid input")
