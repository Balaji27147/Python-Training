n = 1000
i = 1
while i <= n:
    k = i
    j = 1
    total = 0

    while j < k:
        if k % j == 0:
            total = total + j
        j = j + 1

    if k == total:
        print(k)

    i = i + 1     


