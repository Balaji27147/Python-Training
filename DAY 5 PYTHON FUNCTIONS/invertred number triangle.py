r =int(input("enter the number:"))
for i in range(0, r):
    for j in range(0, r-i):
        print(j, end=" ")
        j+=1
    print()
