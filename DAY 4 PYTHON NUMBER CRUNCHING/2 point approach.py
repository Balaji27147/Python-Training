s = "LEVEL"
n = len(s)
flag = True

for i in range(n//2):
    if s[i] != s[n-i-1]:
        flag = False
        break

print("Palindrome" if flag else "Not a palindrome")