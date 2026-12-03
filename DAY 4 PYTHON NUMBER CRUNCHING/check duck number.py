num = int(input("Enter a number: "))
temp = num
flag = 0
while temp > 0:
  digit = temp % 10
  if digit == 0:
    flag = 1
    break
  temp = temp // 10
if num > 0 and flag == 1:
  print(num, "is a Duck number")
else:
  print(num, "is not a Duck number")
