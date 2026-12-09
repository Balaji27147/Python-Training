num=[1,2,4,3,5,4,12,0]
for i in range(len(num)):
   for j in range(i+1,len(num)):
        if num[i] > num[j]:
            num[i],num[j]=num[j],num[i]
print(num)