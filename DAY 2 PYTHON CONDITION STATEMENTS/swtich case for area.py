a=int(input("enter the case 1(square) 2(circle) 3(rectangle):"))
match a:
    case 1:
         s=(int(input("enter the side of square:")))
         print("area of square is:",s*s)
    case 2:
            r=(int(input("enter the radius of circle:")))
            print("area of circle is:",3.14*r*r)
    case 3:
        l=int(input("enter the length of rectangle:"))
        b=int(input("enter the breadth of rectangle:"))
        print("area of rectangle is :",l*b)
    case _:
        print("only 1,2,3 are valid inputs")

