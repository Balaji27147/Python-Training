a,b,c,d=input("enter the numbers:").split()
print(a if a>b and a>c and a>d else b if b>c and b>d else c if c>d else d)