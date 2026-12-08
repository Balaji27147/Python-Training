n = int(input("Enter a number: "))
target = int(input("Enter target: "))
digits = []
while n > 0:
    digit = n % 10
    digits.append(digit)
    n = n // 10
digits.reverse()
for i in range(len(digits)):
    for j in range(i + 1, len(digits)):
        if digits[i] + digits[j] == target:
            print(digits[i], digits[j])