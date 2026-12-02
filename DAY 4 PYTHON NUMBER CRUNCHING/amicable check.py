x=int(input("enter the value of x:"))
y=int(input("enter the value of y:"))
print(x,y)
amix=0
amiy=0
for i in range(1,x//2+1):
    if x % i==0:
        amix+=i
for i in range(1,y//2+1):
    if y % i==0:
        amiy+=i
if amix==y and amiy==x:
    print(f"{x} and {y} are Amicable pairs")
else:
    print(f"{x} and {y} are not Amicable pairs")