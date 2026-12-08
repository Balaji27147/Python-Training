n = int(input("Enter number: "))
temp = n
s = 0
while temp > 0:
    s = s + temp % 10
    temp = temp // 10
temp = n
i = 2
p = 0
while temp > 1:
    if temp % i == 0:
        p = p + i % 10
        if i >= 10:
            p = p + (i // 10) % 10
        temp = temp // i
    else:
        i = i + 1
if s == p and n > 1:
    print("Smith Number")
else:
    print("Not Smith Number")