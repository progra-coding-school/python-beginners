
# EB Bill Calculator Using Functions

def get_consumer_details():
    name = input("Enter consumer name: ")
    units = int(input("Enter electricity units consumed: "))
    return name, units


def calculate_bill(units):

    if units <= 100:
        bill = units * 2

    elif units <= 200:
        bill = (100 * 2) + ((units - 100) * 3)

    else:
        bill = (100 * 2) + (100 * 3) + ((units - 200) * 5)

    return bill


def display_bill(name, units, bill):
    print("\n----- EB BILL DETAILS -----")
    print("Consumer Name:", name)
    print("Units Consumed:", units)
    print("Total EB Bill: Rs.", bill)


# Main Program

name, units = get_consumer_details()

bill = calculate_bill(units)

display_bill(name, units, bill)
