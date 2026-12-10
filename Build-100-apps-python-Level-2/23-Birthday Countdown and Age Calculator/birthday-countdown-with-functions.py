
# Birthday Countdown and Age Calculator Using Functions

from datetime import date


def get_birth_details():
    name = input("Enter your name: ")
    print("Enter your date of birth:")
    day = int(input("  Day (1-31): "))
    month = int(input("  Month (1-12): "))
    year = int(input("  Year (e.g. 2014): "))

    birth_date = date(year, month, day)
    return name, birth_date


def get_birthday_day(birth_date, year):
    birthday_day = birth_date.day

    # Born on 29 February? In a year with no 29 February
    # (year % 4 is not 0), the birthday is celebrated on 28 February.
    if birth_date.month == 2 and birth_date.day == 29 and year % 4 != 0:
        birthday_day = 28

    return birthday_day


def calculate_age(birth_date, today):
    age = today.year - birth_date.year
    birthday_day = get_birthday_day(birth_date, today.year)

    # Subtract 1 if the birthday has not come yet this year
    if today.month < birth_date.month or (today.month == birth_date.month and today.day < birthday_day):
        age = age - 1

    return age


def get_next_birthday(birth_date, today):
    birthday_day = get_birthday_day(birth_date, today.year)
    next_birthday = date(today.year, birth_date.month, birthday_day)

    # If this year's birthday has passed, use next year
    if next_birthday < today:
        birthday_day = get_birthday_day(birth_date, today.year + 1)
        next_birthday = date(today.year + 1, birth_date.month, birthday_day)

    return next_birthday


def calculate_days_between(start_date, end_date):
    days = (end_date - start_date).days
    return days


def get_birthday_message(name, days_until, age):

    if days_until == 0:
        message = "HAPPY BIRTHDAY, " + name + "! You are " + str(age) + " today!"

    elif days_until <= 7:
        message = "It's birthday week! Only " + str(days_until) + " days to go!"

    elif days_until <= 30:
        message = "Less than a month to go. Start planning the party!"

    else:
        message = str(days_until) + " days to go. Keep waiting!"

    return message


def display_report(name, birth_date, today, age, days_lived,
                   next_birthday, weekday, turning_age, days_until, message):
    print("\n----- BIRTHDAY REPORT -----")
    print("Name:", name)
    print("Date of Birth:", birth_date)
    print("Today:", today)
    print("Age:", age, "years")
    print("Days Lived:", days_lived, "days")
    print("Next Birthday:", next_birthday, "(" + weekday + ") - turning", turning_age)
    print("Days to Go:", days_until)
    print(message)


# Main Program

name, birth_date = get_birth_details()

today = date.today()

age = calculate_age(birth_date, today)

next_birthday = get_next_birthday(birth_date, today)

days_until = calculate_days_between(today, next_birthday)
days_lived = calculate_days_between(birth_date, today)

weekday = next_birthday.strftime("%A")

if days_until == 0:
    turning_age = age
else:
    turning_age = age + 1

message = get_birthday_message(name, days_until, age)

display_report(name, birth_date, today, age, days_lived,
               next_birthday, weekday, turning_age, days_until, message)
