s=int(input("enter the number:"))
auto=(s*s)%(10**len(str(s)))
print(s*s)
if auto==s:
     print("it is an automorphic number")
else:
    print("not a automorphic number")