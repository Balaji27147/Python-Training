n = int(input("Enter N: "))
i = 1
while i <= n:
    j = 1
    s = 0
    while j < i:
        if i % j == 0:
            s = s + j
        j = j + 1
    if s > i:
        print(i, "Abundant")
    elif s < i:
        print(i, "Deficient")
    i = i + 1