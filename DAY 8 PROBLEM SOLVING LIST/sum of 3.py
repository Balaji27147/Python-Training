num = [1, 2, 3, 2, 2, ]
mid = len(num) // 2
first = num[:mid]
second = num[mid:]
same = sum(first) == sum(second)
print(first)
print(second)
if same:
    print(sum(first),"==",sum(second))
else:
    print("not same ")
