
# Exam Study Planner

# Hours needed to study one chapter (constant)
HOURS_PER_CHAPTER = 2

name = input("Enter your name: ")
days_left = int(input("How many days are left for the exam? "))
hours_per_day = int(input("How many hours can you study each day? "))

# Get the three subjects
subject1 = input("\nEnter subject 1 name: ")
chapters1 = int(input("Chapters left in " + subject1 + ": "))

subject2 = input("Enter subject 2 name: ")
chapters2 = int(input("Chapters left in " + subject2 + ": "))

subject3 = input("Enter subject 3 name: ")
chapters3 = int(input("Chapters left in " + subject3 + ": "))

# Calculate the total chapters
total_chapters = chapters1 + chapters2 + chapters3

# Hours needed for each subject
hours1 = chapters1 * HOURS_PER_CHAPTER
hours2 = chapters2 * HOURS_PER_CHAPTER
hours3 = chapters3 * HOURS_PER_CHAPTER

# Each subject's share of study time
share1 = round(chapters1 / total_chapters * 100, 1)
share2 = round(chapters2 / total_chapters * 100, 1)
share3 = round(chapters3 / total_chapters * 100, 1)

# Total hours needed, hours available and chapters per day
total_hours_needed = total_chapters * HOURS_PER_CHAPTER
hours_available = days_left * hours_per_day
chapters_per_day = round(total_chapters / days_left, 1)

# Check the plan
if total_hours_needed <= hours_available:
    spare_hours = hours_available - total_hours_needed
    status = "On track! You have " + str(spare_hours) + " spare hours for revision."

else:
    extra_per_day = round((total_hours_needed - hours_available) / days_left, 2)

    if extra_per_day <= 2:
        status = "Study " + str(extra_per_day) + " more hours every day to finish."
    else:
        status = "Very tight! Start today and ask your teacher for help."

print("\n----- STUDY PLAN FOR", name.upper(), "-----")
print(subject1, ":", chapters1, "chapters,", hours1, "hours,", share1, "% of study time")
print(subject2, ":", chapters2, "chapters,", hours2, "hours,", share2, "% of study time")
print(subject3, ":", chapters3, "chapters,", hours3, "hours,", share3, "% of study time")
print("\nTotal Chapters:", total_chapters)
print("Total Hours Needed:", total_hours_needed)
print("Hours Available:", hours_available, "(", days_left, "days x", hours_per_day, "hours )")
print("Chapters per Day:", chapters_per_day)
print("Plan Status:", status)
