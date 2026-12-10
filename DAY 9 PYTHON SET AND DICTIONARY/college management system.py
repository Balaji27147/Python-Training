
students = {}

while True:
    print("\n1. Add Student")
    print("2. Display Students")
    print("3. Search Student")
    print("4. Delete Student")
    print("5. Exit")

    choice = int(input("Enter choice: "))

    if choice == 1:
        roll = input("Enter Roll Number: ")
        name = input("Enter Name: ")
        dept = input("Enter Department: ")
        mark = int(input("Enter Mark: "))

        students[roll] = {
            "Name": name,
            "Department": dept,
            "Mark": mark
        }
        print("Student Added!")

    elif choice == 2:
        for roll, details in students.items():
            print("\nRoll No:", roll)
            for key, value in details.items():
                print(key, ":", value)

    elif choice == 3:
        roll = input("Enter Roll Number: ")
        if roll in students:
            print(students[roll])
        else:
            print("Student Not Found")

    elif choice == 4:
        roll = input("Enter Roll Number: ")
        if roll in students:
            del students[roll]
            print("Record Deleted!")
        else:
            print("Student Not Found")

    elif choice == 5:
        break

    else:
        print("Invalid Choice")
