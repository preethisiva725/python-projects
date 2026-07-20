students = []

while True:
    print("\n===== Student Management System =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Exit")

    choice = input("Enter your choice: ")

    # Add Student
    if choice == "1":
        name = input("Enter student name: ")
        age = input("Enter age: ")
        course = input("Enter course: ")

        student = {
            "Name": name,
            "Age": age,
            "Course": course
        }

        students.append(student)
        print("Student added successfully!")

    # View Students
    elif choice == "2":
        if len(students) == 0:
            print("No students found.")
        else:
            print("\n===== Student Records =====")
            for i, student in enumerate(students, start=1):
                print(f"\nStudent {i}")
                print("Name   :", student["Name"])
                print("Age    :", student["Age"])
                print("Course :", student["Course"])

    # Search Student
    elif choice == "3":
        search_name = input("Enter student name to search: ")

        found = False

        for student in students:
            if student["Name"].lower() == search_name.lower():
                print("\nStudent Found!")
                print("Name   :", student["Name"])
                print("Age    :", student["Age"])
                print("Course :", student["Course"])
                found = True
                break

        if not found:
            print("Student not found.")

    # Exit
    elif choice == "4":
        print("Thank you for using Student Management System!")
        break

    # Invalid Choice
    else:
        print("Invalid choice! Please enter 1 to 4.")