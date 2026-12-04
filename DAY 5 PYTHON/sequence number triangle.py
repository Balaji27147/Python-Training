r =int(input("enter the number:"))
n=1
for i in range(0,r ):
    for j in range(0, i):
        print(n, end=" ")
        n+=1
    print()
