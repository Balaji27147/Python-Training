n = int(input("Enter number: "))
i = 0
while i <= 9:
    temp = n
    count = 0
    while temp > 0:
        if temp % 10 == i:
            count = 1
        temp = temp // 10
    if count == 0:
        print(i)
    i = i + 1