a = [10, 10, 20, 30, 35, 40, 20]
num_count=0
count = 0
total_sum = 0
max_val = a[0]
for i in a:
    count += 1
    total_sum += i
    if i > max_val:
        max_val = i
for i in range(len(a)):
    for j in range(i+1, len(a)):
        if a[i] > a[j]:
            a[i], a[j] = a[j], a[i]
print("the total elements in the list:",count)
print("the sum of all the  elements in the list:",total_sum)
print("the maximum value present in the element:",max_val)
print("the sorted order of the list:",a)
