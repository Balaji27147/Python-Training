s1=int(input("enter the mark:"))
s2=int(input("enter the mark:"))
s3=int(input("enter the mark:"))
s4=int(input("enter the mark:"))
s5=int(input("enter the mark:"))
total = s1+s2+s3+s4+s5
print(total)
avg=(s1+s2+s3+s4+s5)/5
print("the average mark:",avg)
if s1>40 and s2>40 and s3> 40 and s4>40 and s5>40:
    print("pass")
else:
    print("failed")
if total >400 and total<500:
    print("grade A")
elif total>350 and total<450:
     print("grade B")
elif total<350:
    print("grade c")


