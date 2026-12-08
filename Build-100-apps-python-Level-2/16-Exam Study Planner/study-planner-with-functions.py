
# Exam Study Planner Using Functions

# Hours needed to study one chapter (constant)
HOURS_PER_CHAPTER = 2


def get_student_details():
    name = input("Enter your name: ")
    days_left = int(input("How many days are left for the exam? "))
    hours_per_day = int(input("How many hours can you study each day? "))
    return name, days_left, hours_per_day


def get_subject(subject_number):
    subject = input("\nEnter subject " + str(subject_number) + " name: ")
    chapters = int(input("Chapters left in " + subject + ": "))
    return subject, chapters


def calculate_hours_needed(chapters):
    hours = chapters * HOURS_PER_CHAPTER
    return hours


def calculate_share(chapters, total_chapters):
    share = round(chapters / total_chapters * 100, 1)
    return share


def check_plan(total_hours_needed, hours_available, days_left):

    if total_hours_needed <= hours_available:
        spare_hours = hours_available - total_hours_needed
        status = "On track! You have " + str(spare_hours) + " spare hours for revision."

    else:
        extra_per_day = round((total_hours_needed - hours_available) / days_left, 2)

        if extra_per_day <= 2:
            status = "Study " + str(extra_per_day) + " more hours every day to finish."
        else:
            status = "Very tight! Start today and ask your teacher for help."

    return status


def display_subject(subject, chapters, hours, share):
    print(subject, ":", chapters, "chapters,", hours, "hours,", share, "% of study time")


# Main Program

name, days_left, hours_per_day = get_student_details()

subject1, chapters1 = get_subject(1)
subject2, chapters2 = get_subject(2)
subject3, chapters3 = get_subject(3)

total_chapters = chapters1 + chapters2 + chapters3

hours1 = calculate_hours_needed(chapters1)
hours2 = calculate_hours_needed(chapters2)
hours3 = calculate_hours_needed(chapters3)
total_hours_needed = calculate_hours_needed(total_chapters)

share1 = calculate_share(chapters1, total_chapters)
share2 = calculate_share(chapters2, total_chapters)
share3 = calculate_share(chapters3, total_chapters)

hours_available = days_left * hours_per_day
chapters_per_day = round(total_chapters / days_left, 1)

status = check_plan(total_hours_needed, hours_available, days_left)

print("\n----- STUDY PLAN FOR", name.upper(), "-----")
display_subject(subject1, chapters1, hours1, share1)
display_subject(subject2, chapters2, hours2, share2)
display_subject(subject3, chapters3, hours3, share3)
print("\nTotal Chapters:", total_chapters)
print("Total Hours Needed:", total_hours_needed)
print("Hours Available:", hours_available, "(", days_left, "days x", hours_per_day, "hours )")
print("Chapters per Day:", chapters_per_day)
print("Plan Status:", status)
