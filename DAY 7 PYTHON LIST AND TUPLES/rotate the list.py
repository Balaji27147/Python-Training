count = int(input("enter the count of rotation : "))
a = [1, 2, 3, 4, 5]
if count>=0:
    for i in range(count):
        a = a[-1:] + a[:-1]
    print("right to left:",a)
else:
    for i in range(abs(count)):
        a = a[1:] + a[:1]
    print("left to right:",a)