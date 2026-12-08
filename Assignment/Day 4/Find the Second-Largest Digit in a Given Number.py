n = int(input("Enter a number: "))
digits = []
while n > 0:
    digit = n % 10
    if digit not in digits:
        digits.append(digit)
    n = n // 10
digits.sort()
print("Second largest digit:", digits[-2])