n = int(input("Enter the value of n: "))
i = 10
while i <= n:
    temp = i
    seen = []
    has_duplicate = False
    while temp > 0:
        digit = temp % 10
        j = 0
        while j < len(seen):
            if seen[j] == digit:
                has_duplicate = True
                break
            j += 1     
        if has_duplicate:
            break    
        seen += [digit]
        temp //= 10
    if has_duplicate:
        print(i, end=" ")       
    i += 1
