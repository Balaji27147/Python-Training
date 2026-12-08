a=[2,5,6,9,11]
b=[6,7,8]
c=[]
for i in a:
    if i not in b:
        c.append(i)
print(c)
for i in b:
    if i not in a:
        c.append(i)
print(c)