
# Name: Md Abdush Shamad Azam
# Roll No: RU-25-10805
# Unit: 1
# Question No: 1.3

subjects = ("Python", "Java", "Maths", "AI & ML")

n = int(input("Enter number of students: "))

students = []

for i in range(n):
    print("\nEnter details of student", i + 1)

    roll_no = input("Enter roll number: ")
    name = input("Enter name: ")

    marks = []

    for subject in subjects:
        mark = float(input("Enter marks in " + subject + ": "))
        marks.append(mark)

    student = (roll_no, name, tuple(marks))
    students.append(student)

students = tuple(students)

print("\n----- Student Gradebook -----")

results = []

for roll_no, name, marks in students:
    total = sum(marks)
    percentage = total / 4

    if percentage >= 90:
        grade = "A"
    elif percentage >= 80:
        grade = "B"
    elif percentage >= 70:
        grade = "C"
    elif percentage >= 60:
        grade = "D"
    else:
        grade = "F"

    results.append((roll_no, name, total, percentage, grade))

    print("\nRoll Number:", roll_no)
    print("Name:", name)
    print("Marks:", marks)
    print("Total Marks:", total)
    print("Percentage:", round(percentage, 2), "%")
    print("Grade:", grade)

topper = max(results, key=lambda x: x[3])
lowest = min(results, key=lambda x: x[3])

print("\n----- Class Performance -----")

print("Class Topper:", topper[1])
print("Topper Percentage:", round(topper[3], 2), "%")

print("Lowest Scorer:", lowest[1])
print("Lowest Percentage:", round(lowest[3], 2), "%")

print("\n----- Subject-wise Average -----")

for i in range(4):
    total = 0

    for student in students:
        total += student[2][i]

    average = total / n
    print(subjects[i], "Average:", round(average, 2))

pass_count = 0

for student in students:
    if all(mark >= 40 for mark in student[2]):
        pass_count += 1

print("\nStudents Passing All Subjects:", pass_count)

ranked_students = sorted(results, key=lambda x: x[3], reverse=True)

ranked_tuple = tuple(
    (student[1], round(student[3], 2))
    for student in ranked_students
)

print("\n----- Student Ranking -----")

for i, student in enumerate(ranked_tuple, start=1):
    print(i, student[0], "-", student[1], "%")

print("\nProgram Completed!")
print("Thank you for using the Student Gradebook Program!")
print("Developed by: Md Abdush Shamad Azam (RU-25-10805)")
