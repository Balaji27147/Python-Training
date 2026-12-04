r = int(input("enter the count: "))
for i in range(0, r):
    for s in range(0, r - i - 1):
        print(" ", end="")
    for j in range(0, i + 1):
        print("*", end=" ")
    print()
