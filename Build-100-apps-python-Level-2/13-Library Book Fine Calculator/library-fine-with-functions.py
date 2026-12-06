
# Library Book Fine Calculator Using Functions

# Library rules (constants)
LOAN_DAYS = 14
MAX_FINE = 100


def get_book_details():
    name = input("Enter student name: ")
    book = input("Enter book title: ")
    days_kept = int(input("Enter number of days the book was kept: "))
    return name, book, days_kept


def calculate_late_days(days_kept):

    if days_kept > LOAN_DAYS:
        late_days = days_kept - LOAN_DAYS

    else:
        late_days = 0

    return late_days


def calculate_fine(late_days):

    if late_days <= 7:
        fine = late_days * 2

    else:
        fine = (7 * 2) + ((late_days - 7) * 5)

    return fine


def apply_max_fine(fine):

    if fine > MAX_FINE:
        fine_to_pay = MAX_FINE

    else:
        fine_to_pay = fine

    return fine_to_pay


def get_status(late_days, fine):

    if late_days == 0:
        status = "Returned on time. Thank you!"

    elif fine > MAX_FINE:
        status = "Maximum fine reached! Please return books on time."

    else:
        status = "Late return. Please pay the fine."

    return status


def display_receipt(name, book, days_kept, late_days,
                    fine, fine_to_pay, status):
    print("\n----- LIBRARY FINE RECEIPT -----")
    print("Student:", name)
    print("Book:", book)
    print("Days Kept:", days_kept, "(Allowed:", LOAN_DAYS, "days)")
    print("Late Days:", late_days)
    print("Fine Calculated: Rs.", fine)
    print("Fine to Pay: Rs.", fine_to_pay)
    print("Status:", status)


# Main Program

name, book, days_kept = get_book_details()

late_days = calculate_late_days(days_kept)

fine = calculate_fine(late_days)

fine_to_pay = apply_max_fine(fine)

status = get_status(late_days, fine)

display_receipt(name, book, days_kept, late_days,
                fine, fine_to_pay, status)
