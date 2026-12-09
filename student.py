
from storage import save_students


# Show_All_students
def show_all_students(students):
    for student in students:
        print("--------------------")
        print("ID:", student["id"])
        print("Name:", student["name"])
        print("Age:", student["age"])
        print("Major:", student["major"])
        print("Score:", student["score"])


# Add_student
def add_student(students):

    try:
        student_id = int(input("Enter student ID: "))
        for student in students:
            if student["id"] == student_id:
                print("Student ID already exists!")
                return
    except ValueError:
        print("Invalid ID. Please enter a number.")
        return
    
    name = input("Enter student name: ").strip()
    if name.strip() == "":
        print("Invalid name. Please enter a name.")
        return

    try:
        age = int(input("Enter student age: "))
        if age <= 0:
            print("Invalid age. Age must be greater than 0.")
            return
    except ValueError:
        print("Invalid Age. Please enter a number.")
        return
    
    major = input("Enter student major: ").strip()
    if major.strip() == "":
        print("Invalid major. Please enter a major.")
        return
    try:
        score = int(input("Enter student score: "))
    except ValueError:
        print("Invalid Score. Please enter a number.")
        return
        
    if score > 100 or score < 0:
        print("Invalid score")
        return

    new_student = {
        "id": student_id,
        "name": name,
        "age": age,
        "major": major,
        "score": score
        }


    students.append(new_student)
    save_students(students)

    print("Student added successfully!")


# Delete_student
def delete_student(students):
    try:
        student_id = int(input("Enter student ID to delete: "))
    except ValueError:
        print("Invalid ID. Please enter a number.")
        return
    for student in students:
        if student["id"] == student_id:
            students.remove(student)
            save_students(students)
            print("Student deleted successfully!")
            break
    else:
        print("Student not found")


# Update_student
def update_student(students):
    try:
        student_id = int(input("Enter student ID to update: "))
    except ValueError:
        print("Invalid ID. Please enter a number.")
        return
    for student in students:
        if student["id"] == student_id:

            print("---------------------------")
            print("What do you want to update?")
            print("1. Name")
            print("2. Age")
            print("3. Major")
            print("4. Score")
            print("0. Cancel")

            choice = input("Please select: ")

            if choice == "1":
                new_name = input("Enter new name: ").strip()

                if new_name == "":
                    print("Invalid name")
                    return
                
                student["name"] = new_name
                save_students(students)
                print("Student name updated successfully!")
                break

            elif choice == "2":
                try:
                    new_age = int(input("Enter new age: "))
                except ValueError:
                    print("Invalid age. Please enter a number.")
                    return
                if new_age <= 0:
                    print("Invalid age")
                    return
                
                student["age"] = new_age
                save_students(students)
                print("Student age updated successfully!")
                break

            elif choice == "3":
                new_major = input("Enter new major: ").strip()

                if new_major == "":
                    print("Invalid major")
                    return
                
                student["major"] = new_major
                save_students(students)
                print("Student major updated successfully!")
                break

            elif choice == "4":
                try:
                    new_score = int(input("Enter new score: "))

                except ValueError:
                    print("Invalid score. Please enter a number.")
                    return
                
                if new_score > 100 or new_score < 0:
                    print("Invalid score")
                    return
                student["score"] = new_score
                save_students(students)
                print("Student updated successfully!")
                break

            elif choice == "0":
                print("Update cancelled.")
                break

            else:
                print("Invalid choice. Please try again.")
                break

    else:
        print("Student not found")


# Search_student
def search_student(students):

    print("-------------------------")
    print("Search Student")
    print("-------------------------")
    print("1. Search by ID")
    print("2. Search by Name")
    print("0. Back")

    choice = input("Please select: ")

    if choice == "1":
        try:
            student_id = int(input("Enter student ID to search: "))
        except ValueError:
            print("Invalid ID. Please enter a number.")
            return
        
        for student in students:
            if student["id"] == student_id:

                print("Student found!")
                print("--------------------")
                print("ID:", student["id"])
                print("Name:", student["name"])
                print("Age:", student["age"])
                print("Major:", student["major"])
                print("Score:", student["score"])
                break
        else:
            print("Student not found")

    elif choice == "2":
        search_name = input("Enter student name to search: ").strip()

        if search_name == "":
            print("Invalid name")
            return
    
        for student in students:
            if student["name"].lower() == search_name.lower():

                print("Student found!")
                print("--------------------")
                print("ID:", student["id"])
                print("Name:", student["name"])
                print("Age:", student["age"])
                print("Major:", student["major"])
                print("Score:", student["score"])
                break

        else:
            print("Student not found")
        

    elif choice == "0":
        print("Back to main menu")

    else:
        print("Invalid choice")
