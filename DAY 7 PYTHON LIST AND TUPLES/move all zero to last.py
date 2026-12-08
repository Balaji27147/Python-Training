a = [0, 34, 0, 32, 55, 0, 11, 65]
non_zeros = []
zeros = []
for num in a:
    if num != 0:
        non_zeros.append(num)
    else:
        zeros.append(num)
result = non_zeros + zeros
print(result)