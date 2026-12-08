a = (1, 2, 3, 4, 5, 6, 7, 4, 2, 5)
b = (4, 5, 6, 7, 8, 9, 10, 1, 2, 6, 8)
inters = ()
for i in range(len(a)):
    for j in range(len(b)):
        if a[i] == b[j] and a[i] not in inters:
            inters += (a[i],)
            uni = ()
for item in a + b:
    if item not in uni:
        uni += (item,)
print("Intersection of a and b:", inters)
print("Union of a and b:", uni)
