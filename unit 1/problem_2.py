# Immutable Student Gradebook Analytics Tuples, Packing/Unpacking, Nested Loops & Formatting
'''Accept details for N students and store them as a nested tuple of tuples: (roll_no, name, (m1, m2, m3, m4)).
Using tuple unpacking and loops, compute each student's total, percentage, and letter grade (A/B/C/D/F). Display 
the class topper, lowest scorer, subject-wise averages, count of students passing all subjects, and a ranked tuple 
of student names sorted by percentage using formatted output.'''
# Immutable Student Gradebook Analytics
# Pratish patel (RU-25-11002)
students = ()

n = int(input("Enter number of students: "))

# Accept student details
for i in range(n):
    print("\nEnter details of Student", i + 1)

    roll_no = int(input("Enter Roll Number: "))
    name = input("Enter Name: ")

    marks = ()

    for j in range(4):
        m = float(input(f"Enter marks of Subject {j + 1}: "))

        while m < 0 or m > 100:
            print("Invalid marks! Enter marks between 0 and 100.")
            m = float(input(f"Enter marks of Subject {j + 1}: "))

        marks += (m,)

    # Tuple packing
    student = (roll_no, name, marks)

    students += (student,)


# Display student results
print("\n========== STUDENT GRADEBOOK ==========")

results = ()

for student in students:

    # Tuple unpacking
    roll, name, marks = student

    total = sum(marks)
    percentage = total / 4

    if percentage >= 90:
        grade = "A"
    elif percentage >= 75:
        grade = "B"
    elif percentage >= 60:
        grade = "C"
    elif percentage >= 40:
        grade = "D"
    else:
        grade = "F"

    result = (roll, name, total, percentage, grade)
    results += (result,)

    print("\nRoll No:", roll)
    print("Name:", name)
    print("Total:", total)
    print("Percentage: {:.2f}%".format(percentage))
    print("Grade:", grade)


# Find topper and lowest scorer
topper = results[0]
lowest = results[0]

for student in results:

    if student[3] > topper[3]:
        topper = student

    if student[3] < lowest[3]:
        lowest = student


print("\n========== CLASS ANALYTICS ==========")

print("\nClass Topper:", topper[1])
print("Topper Percentage: {:.2f}%".format(topper[3]))

print("\nLowest Scorer:", lowest[1])
print("Lowest Percentage: {:.2f}%".format(lowest[3]))


# Subject-wise averages
subject_totals = [0, 0, 0, 0]

for student in students:
    roll, name, marks = student

    for j in range(4):
        subject_totals[j] += marks[j]

print("\nSubject-wise Averages:")

for j in range(4):
    average = subject_totals[j] / n
    print("Subject {}: {:.2f}".format(j + 1, average))


# Count students passing all subjects
pass_count = 0

for student in students:

    roll, name, marks = student

    passed = True

    for mark in marks:
        if mark < 40:
            passed = False
            break

    if passed:
        pass_count += 1

print("\nStudents passing all subjects:", pass_count)


# Rank students by percentage
ranked = sorted(results, key=lambda x: x[3], reverse=True)

# Create ranked tuple of student names
ranked_names = tuple(student[1] for student in ranked)

print("\n========== STUDENT RANKING ==========")

for i, student in enumerate(ranked, start=1):
    print("Rank {}: {} - {:.2f}%".format(
        i, student[1], student[3]
    ))

print("\nRanked Tuple of Names:")
print(ranked_names)

print("\nOriginal Nested Tuple:")
print(students)