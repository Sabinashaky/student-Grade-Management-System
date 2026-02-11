# Student Grade Management System

students = {}

while True:
    print("\n--- STUDENT GRADE MENU ---")
    print("1. Add Student")
    print("2. View Students")
    print("3. Exit")

    choice = input("Enter your choice (1-3): ")

    if choice == "1":
        name = input("Enter student name: ")
        marks = int(input("Enter marks (0–100): "))
        students[name] = marks
        print(" Student added successfully!")

    elif choice == "2":
        if not students:
            print(" No student records found.")
        else:
            print("\nStudent Records:")
            for name, marks in students.items():
                if marks >= 40:
                    result = "Pass"
                else:
                    result = "Fail"
                print(f"Name: {name}, Marks: {marks}, Result: {result}")

    elif choice == "3":
        print(" Program closed.")
        break

    else:
        print(" Invalid choice. Try again.")