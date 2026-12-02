a,b,c,d,e=input("enter the numbers:").split(" ")
print(a,b,c,d,e)
if a>b and a>c and a>d and a>e:
    print("the maximum number is:",a)
elif b>a and b>c and b>d and b>e:
    print("the maximum number is:",b)
elif c>a and c>b and c>d and c>e:
    print("the maximum number is:",c)
elif d>a and d>b and d>c and d>e:
    print("the maximum number is:",d)
else:
    print("the maximum number is:",e)