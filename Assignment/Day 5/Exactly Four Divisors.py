n = int(input("Enter N: "))
i = 1
while i <= n:
    j = 1
    c = 0
    while j <= i:
        if i % j == 0:
            c = c + 1
        j = j + 1
    if c == 4:
        print(i)
    i = i + 1