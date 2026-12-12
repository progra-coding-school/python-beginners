
# Flatmates Electricity Bill Splitter Using Functions

# Settings (constants)
MIN_FLATMATES = 2
MAX_FLATMATES = 6
HIGH_USE_FACTOR = 1.5


def get_count():
    while True:
        try:
            count = int(input("Number of flatmates (2-6): "))
            if MIN_FLATMATES <= count <= MAX_FLATMATES:
                return count
            print("Please enter 2 to 6.")
        except ValueError:
            print("Please enter a whole number.")


def get_readings():
    while True:
        try:
            previous = float(input("Main meter - previous reading: "))
            current = float(input("Main meter - current reading : "))
            if previous >= 0 and current > previous:
                return previous, current
            print("Current reading must be bigger than the previous reading.")
        except ValueError:
            print("Please enter numbers.")


def get_money(question, allow_zero, error):

    # A money value: more than 0 (or 0 also, if allow_zero)
    while True:
        try:
            value = float(input(question))
            if value > 0 or (allow_zero and value == 0):
                return value
            print(error)
        except ValueError:
            print("Please enter a number.")


def get_flatmates(count):

    # Returns a list of dictionaries with unique names
    flatmates = []
    names_used = []

    for i in range(1, count + 1):
        while True:
            name = input("\nName of flatmate " + str(i) + ": ").strip()
            if name == "":
                print("Name cannot be empty.")
            elif name.lower() in names_used:
                print("This name is already used. Add an initial (e.g. Ravi K).")
            else:
                break

        names_used.append(name.lower())
        flatmates.append({"name": name})

    return flatmates


def get_units(person_name):
    while True:
        try:
            units = float(input("  " + person_name + "'s room units: "))
            if units >= 0:
                return units
            print("  Units cannot be negative.")
        except ValueError:
            print("  Please enter a number.")


def get_room_units(flatmates, total_units):

    # Enter again if room units add up to more than the total
    while True:
        print("\nEnter the room sub-meter units (Total units this month:", total_units, ")")
        room_total = 0

        for person in flatmates:
            person["room_units"] = get_units(person["name"])
            room_total = room_total + person["room_units"]

        if room_total <= total_units:
            return room_total

        print("Room units (", room_total, ") are MORE than total units (", total_units, ")!")
        print("Please check the sub-meters and enter again.")


def split_bill(flatmates, common_units, rate, fixed_charge):

    # Adds common_share, units and pay to each flatmate
    common_share = common_units / len(flatmates)
    fixed_share = fixed_charge / len(flatmates)

    for person in flatmates:
        person["common_share"] = common_share
        person["units"] = person["room_units"] + common_share
        person["pay"] = round(person["units"] * rate + fixed_share, 2)


def find_top_user(flatmates):
    top_user = flatmates[0]
    for person in flatmates:
        if person["units"] > top_user["units"]:
            top_user = person
    return top_user


def display_report(flatmates, total_units, room_total, common_units, rate, fixed_charge):

    total_bill = total_units * rate + fixed_charge
    average_room = room_total / len(flatmates)

    print("\n----- BILL SPLIT REPORT -----")
    print("Total Units:", total_units, "| Room Units:", room_total, "| Common Units:", common_units)
    print("Rate: Rs.", rate, "per unit | Fixed Charge: Rs.", fixed_charge)
    print("Total Bill: Rs.", round(total_bill, 2))
    print()

    total_paid = 0
    for person in flatmates:
        total_paid = total_paid + person["pay"]
        print(person["name"], "| Room:", person["room_units"],
              "| Common:", round(person["common_share"], 2),
              "| Total:", round(person["units"], 2), "units",
              "| Pays: Rs.", person["pay"])

    print("\nSum of payments: Rs.", round(total_paid, 2))

    if abs(total_paid - total_bill) < 0.05:
        print("Check: Matches the total bill.")
    else:
        print("Check: Differs from the bill by Rs.", round(abs(total_paid - total_bill), 2))

    top_user = find_top_user(flatmates)
    print("Most power used by:", top_user["name"], "(", round(top_user["units"], 2), "units )")

    for person in flatmates:
        if average_room > 0 and person["room_units"] > HIGH_USE_FACTOR * average_room:
            print("Power Tip for", person["name"] + ": Your room uses a lot of power. "
                  "Set the AC to 24°C and switch off when you leave!")


# Main Program

print("----- FLATMATES ELECTRICITY BILL SPLITTER -----")

count = get_count()
previous, current = get_readings()
rate = get_money("Rate per unit: Rs.", False, "Rate must be more than 0.")
fixed_charge = get_money("Fixed monthly charge: Rs.", True, "Fixed charge cannot be negative.")

total_units = current - previous

flatmates = get_flatmates(count)

room_total = get_room_units(flatmates, total_units)

common_units = total_units - room_total

split_bill(flatmates, common_units, rate, fixed_charge)

display_report(flatmates, total_units, room_total, common_units, rate, fixed_charge)
