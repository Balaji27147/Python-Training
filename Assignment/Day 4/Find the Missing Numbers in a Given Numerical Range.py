start = int(input("Enter starting number: "))
end = int(input("Enter ending number: "))
numbers = [1, 2, 4, 6, 8, 10]
for i in range(start, end + 1):
    if i not in numbers:
        print(i, end=" ")