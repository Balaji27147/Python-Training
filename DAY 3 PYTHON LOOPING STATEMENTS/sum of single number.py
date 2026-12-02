n = int(input("enter the number : "))
i=0
while n>0:
    d=n%10
    i=i+d
    n=n//10
print(i)