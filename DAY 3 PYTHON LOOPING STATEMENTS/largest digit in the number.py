x = int(input("enter the number "))
largest = 0
while x > 0:
    num = x % 10
    if num > largest:    
        largest = num
    x = x // 10          
print(largest)


