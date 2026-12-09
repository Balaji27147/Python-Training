num = [1,0,-1,0,-2,2]
target = 0
n = len(num)
res = []
for i in range(n):
    for j in range(i + 1, n):
        for k in range(j + 1, n):
            for b in range(k + 1, n):
                if num[i] + num[j] + num[k] + num[b] == target:
                    t = sorted([num[i], num[j], num[k], num[b]])
                    if t not in res:
                        res.append(t)
print(res)