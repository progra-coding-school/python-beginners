def get_student_details():
    name = input("please enter your name: ")
    maths = int(input("please enter your maths marks: "))
    science = int(input("please enter your science marks: "))
    english = int(input("please enter your english marks: "))
    return name, maths, science, english


student_name, maths_marks, science_marks, english_marks = get_student_details()
print("student name: ", student_name)
print("maths marks", maths_marks)
print("science marks", science_marks)
print("english marks", english_marks)


def calculate_total(maths, science, english):
    total = maths + science + english
    return total


total_mark = calculate_total(maths_marks, science_marks, english_marks)
print("my total mark is ", total_mark)


def total_persentage(total):
    persentage = (total / 300) * 100
    return persentage


total_persentage = total_persentage(total_mark)
print("my total persentage", total_persentage)


def calculate_total_grade(persentage, maths, science, english):
    if maths < 35 or science < 35 or english < 35:
        return "F", "fail"
    else:
        if persentage >= 90:
            grade = "A+"
        elif persentage >= 80:
            grade = "A"
        elif persentage >= 70:
            grade = "B"
        elif persentage >= 60:
            grade = "C"
        else:
            grade = "D"
        return grade,"Pass"

grade, result = calculate_total_grade(total_persentage,maths_marks, science_marks, english_marks )









