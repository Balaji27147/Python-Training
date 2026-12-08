a = [12,23,34,45,56,67,78,89,90,]
ch=int(input("enter your choice 1)all index valu 2)particular elements index value:"))
match ch:
    case 1:
        c=int(input("enter the element to know it index value:"))
        print(a.index(c))
    case 2:
        for i in range(len(a)):
            print(a[i],"-->", i)