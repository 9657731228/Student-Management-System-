

students = {}

while True:
    print("\n---- Student Management System ----")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")

    choice = input("Enter your choice: ")

    # Add student
    if choice == "1":
        sid = input("Enter Student ID: ")
        name = input("Enter Name: ")
        age = input("Enter Age: ")
        cls = input("Enter Class: ")

        students[sid] = [name, age, cls]
        print("Student added successfully!")

    # View students
    elif choice == "2":
        if students == {}:
            print("No students found.")
        else:
            print("\nID   Name   Age   Class")
            for sid in students:
                print(sid, students[sid][0], students[sid][1], students[sid][2])

    # Search student
    elif choice == "3":
        sid = input("Enter Student ID to search: ")
        if sid in students:
            print("Name:", students[sid][0])
            print("Age:", students[sid][1])
            print("Class:", students[sid][2])
        else:
            print("Student not found.")

    # Update student
    elif choice == "4":
        sid = input("Enter Student ID to update: ")
        if sid in students:
            students[sid][0] = input("Enter new Name: ")
            students[sid][1] = input("Enter new Age: ")
            students[sid][2] = input("Enter new Class: ")
            print("Student updated successfully!")
        else:
            print("Student not found.")

    # Delete student
    elif choice == "5":
        sid = input("Enter Student ID to delete: ")
        if sid in students:
            del students[sid]
            print("Student deleted successfully")
        else:
            print("Student not found.")

    # Exit
    elif choice == "6":
        print("Thank you! Program ended.")
        break

    else:
        print("Invalid choice! Try again.")
