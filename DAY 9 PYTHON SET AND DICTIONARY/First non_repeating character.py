text = "swiss"
count = {}
for ch in text:
    count[ch] = count.get(ch, 0) + 1
for ch in text:
    if count[ch] == 1:
        print("First Non-Repeating Character:", ch)
        break
else:
    print("None")
