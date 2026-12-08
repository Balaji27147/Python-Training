r = int(input("enter the count: "))
def pattern():
    for i in range(0, r):
        for s in range(0, r - i - 1):
             print(" ", end="")
        for j in range(0, i + 1):
             print("*", end=" ")
        print()
if pattern():
    print("the struture has been created")
else:
    print("the structure has been created")
