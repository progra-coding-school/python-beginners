def get_student_details():
    name = input("Please enter the name: ")
    maths = int(input("Please enter the marks: "))
    science = int(input("Please enter the marks: "))
    english = int(input("Please enter the marks: "))

    return name, maths, science, english


my_name, maths_mark, science_mark, english_mark = get_student_details()

print("My name is:", my_name)
print("maths marks is:", maths_mark)
print("science marks is:", science_mark)
print("english marks is:", english_mark)


def calculate_total(maths_mark, science_mark, english_mark):
    total = maths_mark + science_mark + english_mark
    return total


total_marks = calculate_total(maths_mark, science_mark, english_mark)
print("My total marks is : ", total_marks)


def total_percentage(total):
    percentage = (total / 300) * 100
    return percentage


total_percentage = total_percentage(total_marks)
print("Percentage of marks is : ", total_percentage)


def calculate_grade(maths, science, english, percentage):
    if maths < 35 or science < 35 or english < 35:
        return "F", "Fail"

        if percentage >= 90:
            grade = "A+"
        elif percentage >= 80:
            grade = "A"
        elif percentage >= 70:
            grade = "B"
        elif percentage >= 60:
            grade = "C"
        else:
            grade = "D"
        return grade, "Pass"


def display_report(name, total, percentage, grade, result):
    print("\n--- STUDENT RESULT REPORT ---")
    print("Student:", name)
    print("Total:", total, "/ 300")
    print("Percentage:", percentage)
    print("Grade:", grade)
    print("Result:", result)


def main():
    name, maths, science, english = get_student_details()
    total = calculate_total(maths, science, english)
    percentage = calculate_percentage(total)
    grade, result = calculate_grade(maths, science, english, percentage)
    display_report(name, total, percentage, grade, result)


main()




