n = int(input("Enter number: "))
p = 1
while n > 0:
    d = n % 10
    if d != 0:
        p = p * d
    n = n // 10
print(p)