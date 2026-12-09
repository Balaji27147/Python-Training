a = [100, 4, 200, 1, 3, 2]

a.sort()

count = 1
max_count = 1

for i in range(1, len(a)):
    if a[i] == a[i-1] + 1:
        count += 1
    elif a[i] != a[i-1]:
        count = 1

    if count > max_count:
        max_count = count

print("Longest sequence length:", max_count)