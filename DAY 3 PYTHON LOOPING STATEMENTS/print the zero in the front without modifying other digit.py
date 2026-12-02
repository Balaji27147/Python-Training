x = int(input("enter the number :"))
y = str(x)
print(y)
zero = ""
nonz = ""
i = 0
while i < len(y):
    if y[i] == "0":
        zero += "0"
    else:
        nonz += y[i]
    i += 1
print(nonz + zero )
