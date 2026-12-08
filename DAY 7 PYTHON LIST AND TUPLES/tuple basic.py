a=(1,2,3,4,5,6,7)
print("The data-type of a:",type(a))
b=(10)
print("The data-type of b:",type(b))
print("Tuples  fter slicing:",a[3:9])
print("Reversing the tuple:",a[::-1])
print("Slicing with step value of 2:",a[::2])
if 2 in a:
    print("The value is present!")
else:
    print("The value not present!")