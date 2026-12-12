
# Class Marks Report Card

# Settings (constants)
SUBJECTS = ["English", "Language", "Maths", "Science", "Social"]
MAX_MARK = 100
PASS_MARK = 35
MAX_STUDENTS = 40

print("----- CLASS MARKS REPORT CARD -----")

# Number of students
while True:
    try:
        count = int(input("Number of students (1-40): "))
        if 1 <= count <= MAX_STUDENTS:
            break
        print("Please enter 1 to 40.")
    except ValueError:
        print("Please enter a whole number.")

students = []

# Get each student's name and marks
for i in range(1, count + 1):

    while True:
        name = input("\nStudent " + str(i) + " name: ").strip()
        if name != "":
            break
        print("Name cannot be empty.")

    marks = {}
    for subject in SUBJECTS:
        while True:
            try:
                mark = int(input("  " + subject + " (0-100): "))
                if 0 <= mark <= MAX_MARK:
                    break
                print("  Marks must be 0 to 100.")
            except ValueError:
                print("Please enter a whole number.")
        marks[subject] = mark

    students.append({"name": name, "marks": marks})


# Total, percentage, grade and result for each student
for student in students:

    total = 0
    failed = []
    for subject in SUBJECTS:
        total = total + student["marks"][subject]
        if student["marks"][subject] < PASS_MARK:
            failed.append(subject)

    percentage = total / (len(SUBJECTS) * MAX_MARK) * 100

    if percentage >= 90:
        grade = "A+"
    elif percentage >= 75:
        grade = "A"
    elif percentage >= 60:
        grade = "B"
    elif percentage >= 50:
        grade = "C"
    elif percentage >= 35:
        grade = "D"
    else:
        grade = "E"

    student["total"] = total
    student["percentage"] = round(percentage, 1)
    student["grade"] = grade
    student["failed"] = failed

    if len(failed) == 0:
        student["result"] = "PASS"
    else:
        student["result"] = "FAIL"


# Rank (highest total first; same total = same rank)
ranked = sorted(students, key=lambda s: s["total"], reverse=True)

position = 1
previous_total = None
previous_rank = 0

for student in ranked:
    if student["total"] == previous_total:
        student["rank"] = previous_rank
    else:
        student["rank"] = position

    previous_total = student["total"]
    previous_rank = student["rank"]
    position = position + 1


# Report cards
for student in students:
    print("\n========== REPORT CARD ==========")
    print("Name:", student["name"])
    for subject in SUBJECTS:
        print("  ", subject, ":", student["marks"][subject])
    print("Total:", student["total"], "/", len(SUBJECTS) * MAX_MARK)
    print("Percentage:", student["percentage"], "% | Grade:", student["grade"])
    print("Rank:", student["rank"], "of", count)

    if student["result"] == "PASS":
        print("Result: PASS")
    else:
        print("Result: FAIL in", ", ".join(student["failed"]))


# Rank list
print("\n========== RANK LIST ==========")
for student in ranked:
    print(student["rank"], ".", student["name"], "-", student["total"],
          "(", student["percentage"], "%,", student["grade"], ")", student["result"])


# Class analysis
class_total = 0
pass_count = 0
for student in students:
    class_total = class_total + student["percentage"]
    if student["result"] == "PASS":
        pass_count = pass_count + 1

print("\n========== CLASS ANALYSIS ==========")
print("Class Average:", round(class_total / count, 1), "%")
print("Pass Percentage:", round(pass_count / count * 100, 1), "% (", pass_count, "of", count, ")")

toppers = []
for student in ranked:
    if student["rank"] == 1:
        toppers.append(student["name"])
print("Topper(s):", ", ".join(toppers), "-", ranked[0]["total"], "marks")

print("\nSubject Analysis:")
for subject in SUBJECTS:
    highest = -1
    best_names = []
    subject_total = 0

    for student in students:
        mark = student["marks"][subject]
        subject_total = subject_total + mark

        if mark > highest:
            highest = mark
            best_names = [student["name"]]
        elif mark == highest:
            best_names.append(student["name"])

    print("  ", subject, "| Highest:", highest, "by", ", ".join(best_names),
          "| Average:", round(subject_total / count, 1))

need_help = []
for student in students:
    if student["result"] == "FAIL":
        need_help.append(student["name"] + " (" + ", ".join(student["failed"]) + ")")

if len(need_help) == 0:
    print("\nEveryone passed. Well done, class!")
else:
    print("\nNeed Extra Help:")
    for entry in need_help:
        print("  -", entry)
