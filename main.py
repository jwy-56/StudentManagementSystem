#StudentManagementSystem

# Save and Load
from storage import save_students, load_students

# Student Management
from student import show_all_students,add_student,delete_student,update_student,search_student

# Student_Statistics
from student_statistics import student_statistics


# Default student
students = [
    {
        "id": 1001,
        "name": "person_1",
        "age": 20,
        "major": "Computer Science",
        "score": 85
    },
    {
        "id": 1002,
        "name": "person_2",
        "age": 21,
        "major": "History",
        "score": 95
    },
    {
        "id": 1003,
        "name": "person_3",
        "age": 19,
        "major": "Data Science",
        "score": 73
    }
]

saved_students = load_students()

if saved_students is not None:
    students = saved_students


while True:
    print("=========================")
    print("Student Management System")
    print("=========================")
    print("1. Show All Students")
    print("2. Add Student")
    print("3. Delete Student")
    print("4. Update Student")
    print("5. Search Student")
    print("6. Student Statistics")
    print("7. Save Students")
    print("0. Exit")

    choice = input("Please select: ")

    if choice == "1":
        show_all_students(students)
    elif choice == "2":
        add_student(students)
    elif choice == "3":
        delete_student(students)
    elif choice == "4":
        update_student(students)
    elif choice == "5":
        search_student(students)
    elif choice == "6":
        student_statistics(students)
    elif choice == "7":
        save_students(students)
        print("Students saved successfully!")

    elif choice == "0":
        print("Thank you for using!")
        break

    else:
        print("Invalid choice. Please try again!")