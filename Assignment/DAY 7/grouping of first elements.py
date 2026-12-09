a = [1, 2, 2, 3, 3, 3, 4, 4]

b = []

for i in a:
    if i not in b:
        b.append(i)

for i in b:
    print(i, ":", a.count(i))