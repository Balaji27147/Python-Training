import math
def strong_check():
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
        return True
      else:
        return False
num=int(input("enter the number to check strong number : "))
if strong_check():
  print("it is an strong number")
else:
  print("not a strong number")
