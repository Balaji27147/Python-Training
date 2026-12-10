s = {"Dilip": "pass","Balu": "fail","Balaji": "fail","Jaya": "pass"}
r = {"pass": [], "fail": []}
for name, status in s.items():
    r[status].append(name)
print(r)