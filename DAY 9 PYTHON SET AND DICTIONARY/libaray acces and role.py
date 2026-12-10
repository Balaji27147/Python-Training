s = {"read_books", "search_catelog"}
t = {"read_books", "search_catelog", "download_journals", "upload_paper"}
print("ALL PERMISSION:", s.union(t))
role = input("Enter your Role:").strip().lower()
if role == "student":
    need = input("Enter ur need:")
    if need not in s:
        print("You don't have access for that")
    else:
        print("You have access")
        print(need)
elif role == "teacher":
    needt = input("Enter ur need: ")
    if needt not in t:
        print("You don't have access for that")
    else:
        print("You have access")
        print(needt)
elif role == "admin":
    print("You have access for all")
    print(s.union(t))
else:
    print("Invalid User")
