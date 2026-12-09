matrix = [["1", "0", "1", "0", "0"],["1", "0", "1", "1", "1"],["1", "1", "1", "1", "1"],["1", "0", "0", "1", "0"]]
rows = len(matrix)
cols = len(matrix[0])
widths = [[0] * cols for _ in range(rows)]
max_area = 0
for r in range(rows):
    for c in range(cols):
        if matrix[r][c] == "1":
            if c == 0:
                widths[r][c] = 1
            else:
                widths[r][c] = widths[r][c - 1] + 1
            min_width = widths[r][c]
            for k in range(r, -1, -1):
                if widths[k][c] == 0:
                    break
                if widths[k][c] < min_width:
                    min_width = widths[k][c]
                height = r - k + 1
                area = min_width * height
                if area > max_area:
                    max_area = area
print(max_area)
