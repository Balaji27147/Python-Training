col = ['red', 'green', 'red','BLUE','Blue','RED','green']
for i in range(len(col)):
    for j in range(i + 1, len(col)):
        if col[i] > col[j]:
            col[i], col[j] = col[j], col[i]
print(col)