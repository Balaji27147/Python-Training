n=int(input("enter the number:"))
temp = num
sum=0
pro=0
while temp>0:
    digit=temp%10
    sum=sum+digit
    pro=pro+digit
    temp=temp//10
if sum==pro:
    print("the number is an spy number")
else:
    print("the number is not an spy number")