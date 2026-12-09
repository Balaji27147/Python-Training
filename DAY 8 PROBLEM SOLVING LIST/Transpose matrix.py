matrix = [[1,2,3],[4, 5, 6],[7,8,9]]
trans = []
for j in range(len(matrix)):
    row = []
    for i in range(len(matrix) - 1, -1, -1):
        row.append(matrix[i][j])
    trans.append(row)
print(trans)

