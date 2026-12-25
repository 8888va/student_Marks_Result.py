# Student Marks Result Management System

student = {}

while True:
    print("\n===== STUDENT MARKS RESULT MANAGEMENT =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Marks")
    print("5. Delete Student")
    print("6. Display Result")
    print("7. Exit")

    choice = input("Enter your choice: ")

    # Add Student
    if choice == "1":
        name = input("Enter student name: ")

        if name in student:
            print("Student already exists!")
        else:
            try:
                marks = float(input("Enter marks: "))

                if 0 <= marks <= 100:
                    student[name] = marks
                    print(f"{name} Successfully Added!")
                else:
                    print("Marks must be between 0 and 100.")

            except ValueError:
                print("Please enter valid marks!")

    # View Students
    elif choice == "2":
        if not student:
            print("No students found!")
        else:
            print("\n----- Student List -----")
            for name, marks in student.items():
                print(f"Name: {name} | Marks: {marks}")

    # Search Student
    elif choice == "3":
        name = input("Enter student name: ")

        if name in student:
            print(f"Name: {name}")
            print(f"Marks: {student[name]}")
        else:
            print("Student not found!")

    # Update Marks
    elif choice == "4":
        name = input("Enter student name: ")

        if name in student:
            try:
                marks = float(input("Enter new marks: "))

                if 0 <= marks <= 100:
                    student[name] = marks
                    print("Marks updated successfully!")
                else:
                    print("Marks must be between 0 and 100.")

            except ValueError:
                print("Please enter valid marks!")
        else:
            print("Student not found!")

    # Delete Student
    elif choice == "5":
        name = input("Enter student name: ")

        if name in student:
            del student[name]
            print("Student deleted successfully!")
        else:
            print("Student not found!")

    # Display Result
    elif choice == "6":
        if not student:
            print("No student records found!")
        else:
            print("\n----- STUDENT RESULTS -----")

            for name, marks in student.items():
                print(f"\nStudent Name: {name}")
                print(f"Marks: {marks}")

                if marks >= 75:
                    print("Grade: A")
                    print("Result: PASS")
                elif marks >= 60:
                    print("Grade: B")
                    print("Result: PASS")
                elif marks >= 40:
                    print("Grade: C")
                    print("Result: PASS")
                else:
                    print("Grade: F")
                    print("Result: FAIL")

    # Exit
    elif choice == "7":
        print("Thank you for using Student Result Management System!")
        break

    else:
        print("Invalid input! Please select 1 to 7.")