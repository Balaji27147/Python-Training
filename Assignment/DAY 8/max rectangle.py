matrix = [ ["1","0","1","0","0"],["1","0","1","1","1"],["1","1","1","1","1"],["1","0","0","1","0"]]
rows = len(matrix)
cols = len(matrix[0])
heights = [0] * cols
max_area = 0
for i in range(rows):
    for j in range(cols):
        if matrix[i][j] == "1":
            heights[j] += 1
        else:
            heights[j] = 0
    for j in range(cols):
        width = 0
        for k in range(j, cols):
            if heights[k] == 0:
                break
            width += 1
            area = width * min(heights[j:k+1])
            max_area = max(max_area, area)
print(max_area)