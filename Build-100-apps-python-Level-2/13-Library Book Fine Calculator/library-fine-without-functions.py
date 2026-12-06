
# Library Book Fine Calculator

# Library rules (constants)
LOAN_DAYS = 14
MAX_FINE = 100

name = input("Enter student name: ")
book = input("Enter book title: ")
days_kept = int(input("Enter number of days the book was kept: "))

# Calculate the late days
if days_kept > LOAN_DAYS:
    late_days = days_kept - LOAN_DAYS

else:
    late_days = 0

# Calculate the fine (first 7 late days Rs.2/day, after that Rs.5/day)
if late_days <= 7:
    fine = late_days * 2

else:
    fine = (7 * 2) + ((late_days - 7) * 5)

# Apply the maximum fine
if fine > MAX_FINE:
    fine_to_pay = MAX_FINE

else:
    fine_to_pay = fine

# Decide the status
if late_days == 0:
    status = "Returned on time. Thank you!"

elif fine > MAX_FINE:
    status = "Maximum fine reached! Please return books on time."

else:
    status = "Late return. Please pay the fine."

print("\n----- LIBRARY FINE RECEIPT -----")
print("Student:", name)
print("Book:", book)
print("Days Kept:", days_kept, "(Allowed:", LOAN_DAYS, "days)")
print("Late Days:", late_days)
print("Fine Calculated: Rs.", fine)
print("Fine to Pay: Rs.", fine_to_pay)
print("Status:", status)
