n = int(input("Enter number: "))
sq = n * n
temp = n
flag = 1
while temp > 0:
    if temp % 10 != sq % 10:
        flag = 0
    temp = temp // 10
    sq = sq // 10
if flag == 1:
    print("Automorphic")
else:
    print("Not Automorphic")