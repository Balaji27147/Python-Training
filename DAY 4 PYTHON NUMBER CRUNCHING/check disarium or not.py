import math
num = int(input("Enter a number: "))
temp = num
pos = math.log10(num)
total = 0

while temp > 0:
  digit = temp % 10
  total += digit**pos
  pos -= 1
  temp = temp // 10

if total == num:
  print(num, "is a Disarium number")
else:
  print(num, "is not a Disarium number")
