import math
num = int(input("enter the number: "))
temp = num
total = 0
if temp == 0:
  total = 1
else:
  while temp > 0:
    digit = temp % 10
    total = total + math.factorial(digit)
    temp = temp // 10
if total == num:
  print("it is a strong number")
else:
  print("it is a weak number")
