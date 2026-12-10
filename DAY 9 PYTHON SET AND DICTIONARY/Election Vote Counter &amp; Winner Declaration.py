voters = ["Meera", "Suresh", "Meera", "Anand", "Suresh", "Meera"]
result = {}
for person in voters:
    if person in result:
        result[person] += 1
    else:
        result[person] = 1
print("Vote Count:", result)
topper = max(result, key=result.get)
print("Winner:", topper, "(", result[topper], "votes)")
