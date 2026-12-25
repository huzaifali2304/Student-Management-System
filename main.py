
# Student Management System
# Created by: Muhammad Huzaifa Ali

students = []


# Function to calculate student grade
def calculate_grade(marks):

    if marks >= 90:
        return "A+"
    elif marks >= 80:
        return "A"
    elif marks >= 70:
        return "B"
    elif marks >= 60:
        return "C"
    elif marks >= 50:
        return "D"
    else:
        return "F"


# Function to add a student
def add_student():

    print("\n--- Add New Student ---")

    student_id = input("Enter Student ID: ")

    # Check duplicate ID
    for student in students:
        if student["id"] == student_id:
            print("This Student ID already exists!")
            return

    name = input("Enter Student Name: ")
    age = input("Enter Student Age: ")

    try:
        marks = float(input("Enter Student Marks (0-100): "))

        if marks < 0 or marks > 100:
            print("Marks must be between 0 and 100!")
            return

        student = {
            "id": student_id,
            "name": name,
            "age": age,
            "marks": marks,
            "grade": calculate_grade(marks)
        }

        students.append(student)

        print("Student added successfully!")

    except ValueError:
        print("Please enter valid marks!")


# Function to view all students
def view_students():

    print("\n--- Student Records ---")

    if not students:
        print("No student records found.")
        return

    for student in students:

        print("-------------------------")
        print("ID:", student["id"])
        print("Name:", student["name"])
        print("Age:", student["age"])
        print("Marks:", student["marks"])
        print("Grade:", student["grade"])


# Function to search for a student
def search_student():

    print("\n--- Search Student ---")

    student_id = input("Enter Student ID: ")

    for student in students:

        if student["id"] == student_id:

            print("Student Found!")
            print("Name:", student["name"])
            print("Age:", student["age"])
            print("Marks:", student["marks"])
            print("Grade:", student["grade"])

            return

    print("Student not found!")


# Function to update student information
def update_student():

    print("\n--- Update Student ---")

    student_id = input("Enter Student ID: ")

    for student in students:

        if student["id"] == student_id:

            print("Leave a field empty to keep its current value.")

            new_name = input("Enter New Name: ")

            if new_name:
                student["name"] = new_name

            new_age = input("Enter New Age: ")

            if new_age:
                student["age"] = new_age

            new_marks = input("Enter New Marks: ")

            if new_marks:

                try:
                    marks = float(new_marks)

                    if marks < 0 or marks > 100:
                        print("Marks must be between 0 and 100!")
                        return

                    student["marks"] = marks
                    student["grade"] = calculate_grade(marks)

                except ValueError:
                    print("Invalid marks!")
                    return

            print("Student updated successfully!")
            return

    print("Student not found!")


# Function to delete a student
def delete_student():

    print("\n--- Delete Student ---")

    student_id = input("Enter Student ID: ")

    for student in students:

        if student["id"] == student_id:

            students.remove(student)

            print("Student deleted successfully!")
            return

    print("Student not found!")


# Main program
def main():

    while True:

        print("\n================================")
        print("     STUDENT MANAGEMENT SYSTEM")
        print("================================")

        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Exit")

        choice = input("\nEnter your choice (1-6): ")

        if choice == "1":
            add_student()

        elif choice == "2":
            view_students()

        elif choice == "3":
            search_student()

        elif choice == "4":
            update_student()

        elif choice == "5":
            delete_student()

        elif choice == "6":
            print("Thank you for using Student Management System!")
            break

        else:
            print("Invalid choice! Please select 1-6.")


# Run the application
if __name__ == "__main__":
    main()
