import math
num = int(input("Enter a number: "))
temp = num
total = 0
digits = math.log10(num)
while temp > 0:
  digit = temp % 10
  total += digit**digits
  temp = temp // 10

if total == num:
  print(num, "is an Armstrong number")
else:
  print(num, "is not an Armstrong number")
