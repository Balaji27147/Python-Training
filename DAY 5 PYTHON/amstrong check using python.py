def armstrong_check(n):
    temp = n
    sum = 0
    p = len(str(n))
    while n > 0:
        digit = n % 10
        sum = sum + digit ** p
        n = n // 10
    if temp == sum:
        return True
    else:
        return False

n = int(input("Enter a number: "))

if armstrong_check(n):
    print("It is an Armstrong number")
else:
    print("It is not an Armstrong number")