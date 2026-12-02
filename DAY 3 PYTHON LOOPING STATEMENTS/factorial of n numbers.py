import math
x=int(input("enter the number : "))
i=1
if x==0:
    print(1)
else:
    while i<=x:
       print(math.factorial(i))
       i=i+1
