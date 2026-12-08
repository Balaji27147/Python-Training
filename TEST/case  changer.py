a = input("Enter a string: ")
ans = ""
for ch in a:
    if ch.isupper():
        ans = ans + ch.lower()
    else:
        ans = ans + ch.upper()
print(ans)