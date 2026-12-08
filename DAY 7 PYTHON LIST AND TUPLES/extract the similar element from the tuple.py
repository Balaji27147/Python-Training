a=(1,2,3,4,5,6,7,4,2,5)
sim=()
for i in range(len(a)):
    for j in range(i + 1, len(a)):
        if a[i] == a[j] and a[i] not in sim :
            sim+=(a[i],)
print(sim)