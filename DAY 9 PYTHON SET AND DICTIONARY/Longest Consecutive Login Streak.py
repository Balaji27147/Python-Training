days = [100, 4, 200, 1, 3, 2, 101]
numbers = set(days)
longest = 0
for num in numbers:
    if num - 1 not in numbers:
        count = 1
        while num + count in numbers:
            count += 1
        longest = max(longest, count)
print("Longest Consecutive Streak:", longest)
