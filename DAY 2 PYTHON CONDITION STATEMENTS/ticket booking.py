n = int(input("Enter number of family members: "))
total = 0
count = 0
child = 0
adult = 0
senior = 0
if n >= 1:
    a1 = int(input("Enter age 1: "))
    if a1 <= 15:
        print("Child - Rs.100")
        total += 100
        child +=1
    elif a1 <= 40:
        print("Adult - Rs.150")
        total += 150
        adult +=1
    else:
        print("Senior - Rs.120")
        total += 120
        senior +=1
    count += 1
if n >= 2:
    a2 = int(input("Enter age 2: "))
    if a2 <= 15:
        print("Child - Rs.100")
        total += 100
        child +=1
    elif a2 <= 40:
        print("Adult - Rs.150")
        total += 150
        adult +=1
    else:
        print("Senior - Rs.120")
        total += 120
        senior +=1
    count += 1
if n >= 3:
    a3 = int(input("Enter age 3: "))
    if a3 <= 15:
        print("Child - Rs.100")
        total += 100
        child +=1
    elif a3 <= 40:
        print("Adult - Rs.150")
        total += 150
        adult +=1
    else:
        print("Senior - Rs.120")
        total += 120
        senior +=1
    count += 1
if n >= 4:
    a4 = int(input("Enter age 4: "))
    if a4 <= 15:
        print("Child - Rs.100")
        total += 100
        child +=1
    elif a4 <= 40:
        print("Adult - Rs.150")
        total += 150
        adult +=1
    else:
        print("Senior - Rs.120")
        total += 120
        senior +=1
    count += 1
if n >= 5:
    a5 = int(input("Enter age 5: "))
    if a5 <= 15:
        print("Child - Rs.100")
        total += 100
        child +=1
    elif a5 <= 40:
        print("Adult - Rs.150")
        total += 150
        adult +=1
    else:
        print("Senior - Rs.120")
        total += 120
        senior +=1
    count += 1
print("Total ticket cost: Rs.", total)
print("Total number of family members: ", count)
print("Number of children: ", child)
print("Number of adults: ", adult)
print("Number of seniors: ", senior)    