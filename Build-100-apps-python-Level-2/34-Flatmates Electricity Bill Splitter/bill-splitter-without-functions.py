
# Flatmates Electricity Bill Splitter

# Settings (constants)
MIN_FLATMATES = 2
MAX_FLATMATES = 6
HIGH_USE_FACTOR = 1.5

print("----- FLATMATES ELECTRICITY BILL SPLITTER -----")

# Number of flatmates
while True:
    try:
        count = int(input("Number of flatmates (2-6): "))
        if MIN_FLATMATES <= count <= MAX_FLATMATES:
            break
        print("Please enter 2 to 6.")
    except ValueError:
        print("Please enter a whole number.")

# Main meter readings
while True:
    try:
        previous = float(input("Main meter - previous reading: "))
        current = float(input("Main meter - current reading : "))
        if previous >= 0 and current > previous:
            break
        print("Current reading must be bigger than the previous reading.")
    except ValueError:
        print("Please enter numbers.")

# Rate per unit
while True:
    try:
        rate = float(input("Rate per unit: Rs."))
        if rate > 0:
            break
        print("Rate must be more than 0.")
    except ValueError:
        print("Please enter a number.")

# Fixed charge
while True:
    try:
        fixed_charge = float(input("Fixed monthly charge: Rs."))
        if fixed_charge >= 0:
            break
        print("Fixed charge cannot be negative.")
    except ValueError:
        print("Please enter a number.")

total_units = current - previous

# Names of the flatmates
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

# Room sub-meter units (enter again if they add up to more than the total)
while True:
    print("\nEnter the room sub-meter units (Total units this month:", total_units, ")")
    room_total = 0

    for person in flatmates:
        while True:
            try:
                units = float(input("  " + person["name"] + "'s room units: "))
                if units >= 0:
                    break
                print("  Units cannot be negative.")
            except ValueError:
                print("  Please enter a number.")

        person["room_units"] = units
        room_total = room_total + units

    if room_total <= total_units:
        break

    print("Room units (", room_total, ") are MORE than total units (", total_units, ")!")
    print("Please check the sub-meters and enter again.")

# Split the bill
common_units = total_units - room_total
common_share = common_units / count
fixed_share = fixed_charge / count
total_bill = total_units * rate + fixed_charge
average_room = room_total / count

total_paid = 0
top_user = flatmates[0]

for person in flatmates:
    person["common_share"] = common_share
    person["units"] = person["room_units"] + common_share
    person["pay"] = round(person["units"] * rate + fixed_share, 2)
    total_paid = total_paid + person["pay"]

    if person["units"] > top_user["units"]:
        top_user = person


# Report
print("\n----- BILL SPLIT REPORT -----")
print("Total Units:", total_units, "| Room Units:", room_total, "| Common Units:", common_units)
print("Rate: Rs.", rate, "per unit | Fixed Charge: Rs.", fixed_charge)
print("Total Bill: Rs.", round(total_bill, 2))
print()

for person in flatmates:
    print(person["name"], "| Room:", person["room_units"],
          "| Common:", round(person["common_share"], 2),
          "| Total:", round(person["units"], 2), "units",
          "| Pays: Rs.", person["pay"])

print("\nSum of payments: Rs.", round(total_paid, 2))

if abs(total_paid - total_bill) < 0.05:
    print("Check: Matches the total bill.")
else:
    print("Check: Differs from the bill by Rs.", round(abs(total_paid - total_bill), 2))

print("Most power used by:", top_user["name"], "(", round(top_user["units"], 2), "units )")

# Power tips
for person in flatmates:
    if average_room > 0 and person["room_units"] > HIGH_USE_FACTOR * average_room:
        print("Power Tip for", person["name"] + ": Your room uses a lot of power. "
              "Set the AC to 24°C and switch off when you leave!")
