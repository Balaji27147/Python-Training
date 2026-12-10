log = ["404", "500", "404", "200", "404", "500", "401"]
counts = {}
for x in log:
    if x != "200":
        counts[x] = counts.get(x, 0) + 1
print("Error counts:", counts)
print("Most frequent error:", max(counts, key=counts.get))