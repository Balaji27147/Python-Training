t = {120, 450, 310, 890, 550, 240}
target = 1000
s = set()
for i in t:
    j = target - i
    if j in s:
        print((j,i))
    s.add(i)