x=int(input("enter the value of x:"))
y=int(input("enter the value fo y:"))
s=min(x,y)
gcd=0
for i in range (1,s+1):
    if x%i==0 and y%i==0: 
       gcd=i
print("the gcd is : ",gcd)