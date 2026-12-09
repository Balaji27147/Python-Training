a = [[1, 1, 1], [1, 0, 1], [1, 1, 1]]
row = []
col = []
for i in range(len(a)):
    for j in range(len(a)):
        if a[i][j] == 0:
            row.append(i)
            col.append(j)
    for j in range(len(a)):
        if i in row or j in col:
            a[i][j] = 0
print(a)