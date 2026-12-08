
# Bus Pass Validity Checker Using Functions

from datetime import date, timedelta


def display_menu():
    print("----- CITY BUS PASS -----")
    print("1. Monthly Pass      - 30 days  - Rs. 500")
    print("2. Quarterly Pass    - 90 days  - Rs. 1350")
    print("3. Half-Yearly Pass  - 180 days - Rs. 2500")


def get_pass_details():
    name = input("\nEnter passenger name: ")
    choice = int(input("Enter pass type (1-3): "))

    print("Enter the date your pass started:")
    day = int(input("  Day (1-31): "))
    month = int(input("  Month (1-12): "))
    year = int(input("  Year (e.g. 2026): "))

    start_date = date(year, month, day)
    return name, choice, start_date


def get_pass_type(choice):

    if choice == 1:
        pass_name = "Monthly Pass"
        validity = 30
        price = 500

    elif choice == 2:
        pass_name = "Quarterly Pass"
        validity = 90
        price = 1350

    elif choice == 3:
        pass_name = "Half-Yearly Pass"
        validity = 180
        price = 2500

    else:
        pass_name = "Invalid"
        validity = 0
        price = 0

    return pass_name, validity, price


def calculate_expiry(start_date, validity):
    expiry_date = start_date + timedelta(days=validity)
    return expiry_date


def calculate_days_left(expiry_date, today):
    days_left = (expiry_date - today).days
    return days_left


def get_pass_status(validity, days_left, price):

    if validity == 0:
        status = "Invalid pass type."

    elif days_left < 0:
        status = "EXPIRED " + str(abs(days_left)) + " days ago! Renew now for Rs. " + str(price) + "."

    elif days_left == 0:
        status = "Expires TODAY! Renew now for Rs. " + str(price) + "."

    elif days_left <= 5:
        status = "Expiring soon! Only " + str(days_left) + " days left. Renew this week."

    else:
        status = "Valid. " + str(days_left) + " days left. Enjoy your ride!"

    return status


def display_report(name, pass_name, start_date, expiry_date,
                   today, days_left, status):
    print("\n----- BUS PASS REPORT -----")
    print("Passenger:", name)
    print("Pass Type:", pass_name)
    print("Start Date:", start_date)
    print("Expiry Date:", expiry_date)
    print("Today:", today)
    print("Days Left:", days_left)
    print("Status:", status)


# Main Program

display_menu()

name, choice, start_date = get_pass_details()

pass_name, validity, price = get_pass_type(choice)

expiry_date = calculate_expiry(start_date, validity)

today = date.today()

days_left = calculate_days_left(expiry_date, today)

status = get_pass_status(validity, days_left, price)

display_report(name, pass_name, start_date, expiry_date,
               today, days_left, status)
