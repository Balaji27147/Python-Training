a = [1, 5, 3, 4, 2]
d = 2

for i in a:
    for j in a:
        if i - j == d:
            print(i, j)