import math
x = int(input("value :"))
n = int(input("power value : "))
sum =0
i=1
while(i<n):
    sum = sum+math.pow(x,i)
    i=i+1
print(sum)