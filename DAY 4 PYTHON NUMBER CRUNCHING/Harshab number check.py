n=int(input("enter the number:"))
sum=0
for i in str(n):
    sum += int(i)
if n % sum==0:
    print("it is Harshab number!")
else:
    print("not a Harshab number!")
