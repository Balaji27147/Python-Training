a = [1, -2, 3, -4, 5, -6]

pos = []
neg = []

for i in a:
    if i >= 0:
        pos.append(i)
    else:
        neg.append(i)

b = []

for i in range(len(pos)):
    b.append(pos[i])
    if i < len(neg):
        b.append(neg[i])

print(b)