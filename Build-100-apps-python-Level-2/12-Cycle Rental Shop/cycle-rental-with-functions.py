
# Cycle Rental Shop Using Functions

# A constant: a value that never changes in the program (written in CAPITALS)
DEPOSIT = 200


def display_menu():
    print("----- RAJU ANNA'S CYCLE RENTAL -----")
    print("1. Kids Cycle    - Rs. 10 per hour")
    print("2. Normal Cycle  - Rs. 20 per hour")
    print("3. Gear Cycle    - Rs. 40 per hour")
    print("Deposit: Rs.", DEPOSIT)


def get_rental_details():
    name = input("\nEnter customer name: ")
    choice = int(input("Enter cycle number (1-3): "))
    hours_booked = int(input("Enter hours booked: "))
    hours_used = int(input("Enter hours actually used: "))
    return name, choice, hours_booked, hours_used


def get_cycle_details(choice):

    if choice == 1:
        cycle = "Kids Cycle"
        rate = 10

    elif choice == 2:
        cycle = "Normal Cycle"
        rate = 20

    elif choice == 3:
        cycle = "Gear Cycle"
        rate = 40

    else:
        cycle = "Invalid Choice"
        rate = 0

    return cycle, rate


def calculate_rent(rate, hours_booked):
    rent = rate * hours_booked
    return rent


def calculate_late_fine(rate, hours_booked, hours_used):

    if hours_used > hours_booked:
        late_hours = hours_used - hours_booked

    else:
        late_hours = 0

    late_fine = late_hours * rate * 2
    return late_hours, late_fine


def calculate_refund(late_hours, late_fine):

    if late_hours == 0:
        refund = DEPOSIT
        extra_to_pay = 0
        status = "Returned on time. Full deposit refunded!"

    elif late_fine <= DEPOSIT:
        refund = DEPOSIT - late_fine
        extra_to_pay = 0
        status = "Late return. Fine cut from deposit."

    else:
        refund = 0
        extra_to_pay = late_fine - DEPOSIT
        status = "Late return. Fine is more than deposit!"

    return refund, extra_to_pay, status


def display_receipt(name, cycle, hours_booked, hours_used, rent,
                    late_hours, late_fine, refund, extra_to_pay,
                    total_cost, status):
    print("\n----- CYCLE RENTAL RECEIPT -----")
    print("Customer:", name)
    print("Cycle:", cycle)
    print("Hours Booked:", hours_booked, "| Hours Used:", hours_used)
    print("Rent: Rs.", rent)
    print("Deposit Paid: Rs.", DEPOSIT)
    print("Late Hours:", late_hours)
    print("Late Fine: Rs.", late_fine)
    print("Deposit Refund: Rs.", refund)
    print("Extra to Pay: Rs.", extra_to_pay)
    print("Total Cost of Ride: Rs.", total_cost)
    print("Status:", status)


# Main Program

display_menu()

name, choice, hours_booked, hours_used = get_rental_details()

cycle, rate = get_cycle_details(choice)

rent = calculate_rent(rate, hours_booked)

late_hours, late_fine = calculate_late_fine(rate, hours_booked, hours_used)

refund, extra_to_pay, status = calculate_refund(late_hours, late_fine)

total_cost = rent + late_fine

display_receipt(name, cycle, hours_booked, hours_used, rent,
                late_hours, late_fine, refund, extra_to_pay,
                total_cost, status)
