x = int(input("Enter the number to find factors: "))
a,b,c=input("Enter three numbers to check: ").split(" ")
if x%a==0:
    print(a,"is a factor of",x)
if x%b==0:  
    print(b,"is a factor of",x)
if x%c==0:
    print(c,"is a factor of",x)
