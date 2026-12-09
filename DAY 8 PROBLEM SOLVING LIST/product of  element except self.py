num=[1,2,3,4]
res=[]
for i in range(len(num)):
    product=1
    for j in range(len(num)):
         if i!=j:
            product*=num[j]
    res.append(product)
print(res)