r =int(input("enter the number:"))
for i in range(1, r):
    for j in range(1, i+1):
        print(j, end=" ")
        j+=1
    print()
