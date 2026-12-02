x = int(input("enter the number to check whether it is neon or not :"))
sq = x ** 2
total = 0
while sq > 0:
    total += sq % 10
    sq //= 10
if total == x:
    print("the number is neon")
else:
    print("the number is not neon")
