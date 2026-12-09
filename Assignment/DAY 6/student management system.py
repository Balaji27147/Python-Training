stud = ["BALAJI", "25/05/2007", "B.TECH CSE"]
while True:
    print("\nCurrent Student Details:", stud)
    print("Menu: 1) Add  2) Modify  3) Remove  4) Preference  5) Exit")  
    ch = int(input("Enter your choice: "))
    match ch:
        case 1:
            eg = input("Enter the element to add: ")
            stud.append(eg)
            print("Added successfully!")
        case 2:
            print("Current list:", stud)
            index = int(input("Enter the index to modify (0, 1, 2...): "))
            if 0 <= index < len(stud):
                new_val = input("Enter the new value: ")
                stud[index] = new_val
                print("Modified successfully!")
            else:
                print("Invalid index!")
        case 3:
            rem = input("Enter the exact element to remove: ")
            if rem in stud:
                stud.remove(rem)
                print("Removed successfully!")
            else:
                print("Element not found in the list!")
        case 4:
            pref = input("Enter student preference (e.g., Hostel / Day Scholar): ")
            stud.append("Preference: " + pref)
            print("Preference added!")
        case 5:
            print("Exiting Student Management System. Goodbye!")
            break
        case _:
            print("Invalid choice! Please enter a number between 1 and 5.")
