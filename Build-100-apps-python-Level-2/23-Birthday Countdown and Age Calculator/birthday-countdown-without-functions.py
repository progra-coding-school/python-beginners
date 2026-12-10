
# Birthday Countdown and Age Calculator

from datetime import date

name = input("Enter your name: ")
print("Enter your date of birth:")
day = int(input("  Day (1-31): "))
month = int(input("  Month (1-12): "))
year = int(input("  Year (e.g. 2014): "))

birth_date = date(year, month, day)
today = date.today()

# Born on 29 February? In a year with no 29 February
# (year % 4 is not 0), the birthday is celebrated on 28 February.
birthday_day = birth_date.day

if birth_date.month == 2 and birth_date.day == 29 and today.year % 4 != 0:
    birthday_day = 28

# Calculate the age (subtract 1 if the birthday has not come yet this year)
age = today.year - birth_date.year

if today.month < birth_date.month or (today.month == birth_date.month and today.day < birthday_day):
    age = age - 1

# Find the next birthday (this year, or next year if it has already passed)
next_birthday = date(today.year, birth_date.month, birthday_day)

if next_birthday < today:
    birthday_day = birth_date.day

    if birth_date.month == 2 and birth_date.day == 29 and (today.year + 1) % 4 != 0:
        birthday_day = 28

    next_birthday = date(today.year + 1, birth_date.month, birthday_day)

# Days until the birthday, and days lived so far
days_until = (next_birthday - today).days
days_lived = (today - birth_date).days

# Day of the week of the next birthday, for example "Saturday"
weekday = next_birthday.strftime("%A")

# The age they will turn on the next birthday
if days_until == 0:
    turning_age = age
else:
    turning_age = age + 1

# Decide the birthday message
if days_until == 0:
    message = "HAPPY BIRTHDAY, " + name + "! You are " + str(age) + " today!"

elif days_until <= 7:
    message = "It's birthday week! Only " + str(days_until) + " days to go!"

elif days_until <= 30:
    message = "Less than a month to go. Start planning the party!"

else:
    message = str(days_until) + " days to go. Keep waiting!"

print("\n----- BIRTHDAY REPORT -----")
print("Name:", name)
print("Date of Birth:", birth_date)
print("Today:", today)
print("Age:", age, "years")
print("Days Lived:", days_lived, "days")
print("Next Birthday:", next_birthday, "(" + weekday + ") - turning", turning_age)
print("Days to Go:", days_until)
print(message)
