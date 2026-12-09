a = input("Enter password: ")
b = True
c = False
special =True
for i in a:
    if i.isalpha():
        b = True
    elif i.isdigit():
        c = True
    else:
        special = True
if len(a) >= 8 and b and c and special:
    print("Valid Password")
else:
    print("Invalid Password")