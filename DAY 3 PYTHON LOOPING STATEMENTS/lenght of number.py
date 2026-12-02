n = int(input("enter the number : "))
len=0
while n>0:
    d=n%10  
    len=len+1
    n=n//10
print(len)