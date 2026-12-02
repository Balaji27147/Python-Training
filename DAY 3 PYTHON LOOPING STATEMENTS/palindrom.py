word= input("enter the word:")
rev = ""
for ch in word:
  rev = ch + rev
if rev == word:
  print("Palindrome")
else:
  print("Not a palindrome")
