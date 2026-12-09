

# Student_statistics
def student_statistics(students):

    if len(students) == 0:
        print("No students.")
        return

    total_score = 0
    high_count = 0
    highest_score = 0
    lowest_score = 100
    total_student = len(students)
    for student in students:

        total_score += student["score"]

        if student["score"] > highest_score:
            highest_score = student["score"]

        if student["score"] < lowest_score:
            lowest_score = student["score"]

        if student["score"] >= 80:
            high_count += 1

    average = total_score / len(students)

    print("---------------------------")
    print("total_student: ",total_student)
    print("total_score: ",total_score)
    print("average: ",round(average, 2))
    print("highest_score: ",highest_score)
    print("lowest_score: ",lowest_score)
    print("high_count: ",high_count)