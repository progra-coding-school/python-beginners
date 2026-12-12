
# Class Marks Report Card Using Functions

# Settings (constants)
SUBJECTS = ["English", "Language", "Maths", "Science", "Social"]
MAX_MARK = 100
PASS_MARK = 35
MAX_STUDENTS = 40


def get_whole_number(question, low, high, error):
    while True:
        try:
            value = int(input(question))
            if low <= value <= high:
                return value
            print(error)
        except ValueError:
            print("Please enter a whole number.")


def get_name(number):
    while True:
        name = input("\nStudent " + str(number) + " name: ").strip()
        if name != "":
            return name
        print("Name cannot be empty.")


def get_students(count):

    # Returns a list of dictionaries: {"name": ..., "marks": {subject: mark}}
    students = []
    for i in range(1, count + 1):
        name = get_name(i)
        marks = {}
        for subject in SUBJECTS:
            marks[subject] = get_whole_number("  " + subject + " (0-100): ", 0, MAX_MARK,
                                              "  Marks must be 0 to 100.")
        students.append({"name": name, "marks": marks})
    return students


def get_grade(percentage):
    if percentage >= 90:
        return "A+"
    elif percentage >= 75:
        return "A"
    elif percentage >= 60:
        return "B"
    elif percentage >= 50:
        return "C"
    elif percentage >= 35:
        return "D"
    else:
        return "E"


def calculate_results(students):

    # Adds total, percentage, grade, failed and result to each student
    for student in students:
        total = 0
        failed = []
        for subject in SUBJECTS:
            total = total + student["marks"][subject]
            if student["marks"][subject] < PASS_MARK:
                failed.append(subject)

        percentage = total / (len(SUBJECTS) * MAX_MARK) * 100

        student["total"] = total
        student["percentage"] = round(percentage, 1)
        student["grade"] = get_grade(percentage)
        student["failed"] = failed

        if len(failed) == 0:
            student["result"] = "PASS"
        else:
            student["result"] = "FAIL"


def get_total(student):
    return student["total"]


def rank_students(students):

    # Highest total first; same total = same rank
    ranked = sorted(students, key=get_total, reverse=True)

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

    return ranked


def print_report_card(student, count):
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


def print_rank_list(ranked):
    print("\n========== RANK LIST ==========")
    for student in ranked:
        print(student["rank"], ".", student["name"], "-", student["total"],
              "(", student["percentage"], "%,", student["grade"], ")", student["result"])


def subject_analysis(students, subject):

    # Returns the highest mark, who got it, and the average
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

    return highest, best_names, round(subject_total / len(students), 1)


def print_class_analysis(students, ranked):
    count = len(students)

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
        highest, best_names, average = subject_analysis(students, subject)
        print("  ", subject, "| Highest:", highest, "by", ", ".join(best_names),
              "| Average:", average)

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


# Main Program

print("----- CLASS MARKS REPORT CARD -----")

count = get_whole_number("Number of students (1-40): ", 1, MAX_STUDENTS, "Please enter 1 to 40.")

students = get_students(count)

calculate_results(students)

ranked = rank_students(students)

for student in students:
    print_report_card(student, count)

print_rank_list(ranked)

print_class_analysis(students, ranked)
