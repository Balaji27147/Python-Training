num = int(input("Enter a number: "))
d = int(input("Enter the digit to count: "))
temp = num
count = 0
if num == 0 and d == 0:
  count = 1
else:
  while temp > 0:
    digit = temp % 10
    if digit == d:
      count += 1
    temp = temp // 10
print( d, ":", count)