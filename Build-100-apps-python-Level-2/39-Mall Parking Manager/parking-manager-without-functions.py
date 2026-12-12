
# Mall Parking Manager

# Settings (constants)
FLOORS = 3
SLOTS = 4
OPEN_HOUR = 9
CLOSE_HOUR = 22
RATES = {"Bike": 20, "Car": 40}         # Rs. per hour
DAY_MAX = {"Bike": 100, "Car": 200}     # Fee never goes above this
EMPTY = "--"

# 2D list: parking[floor][slot]
parking = []
for floor in range(FLOORS):
    row = []
    for slot in range(SLOTS):
        row.append(EMPTY)
    parking.append(row)

# Vehicle number -> details
parked = {}

# Day's totals
collection = 0
bikes_exited = 0
cars_exited = 0

print("----- EXPRESS AVENUE MALL PARKING -----")

while True:
    free = 0
    for floor in range(FLOORS):
        for slot in range(SLOTS):
            if parking[floor][slot] == EMPTY:
                free = free + 1

    print("\n=== MENU ===  (Free slots:", free, "of", FLOORS * SLOTS, ")")
    print("1. Park a vehicle")
    print("2. Exit a vehicle")
    print("3. Show the parking map")
    print("4. Find my vehicle")
    print("5. Close the day")
    choice = input("Choose 1-5: ").strip()

    if choice == "1":
        # Park a vehicle
        if free == 0:
            print("Sorry, parking is FULL!")
            continue

        number = input("Vehicle number: ").strip().upper()
        if number == "":
            print("Vehicle number cannot be empty.")
            continue
        if number in parked:
            print("This vehicle is already parked.")
            continue

        kind = input("Type (B = bike, C = car): ").strip().upper()
        if kind == "B":
            kind = "Bike"
        elif kind == "C":
            kind = "Car"
        else:
            print("Please type B or C.")
            continue

        try:
            entry = int(input("Entry hour (9-21): "))
        except ValueError:
            print("Please enter a whole number.")
            continue
        if entry < OPEN_HOUR or entry > CLOSE_HOUR - 1:
            print("Hour must be from 9 to 21.")
            continue

        # Find the FIRST free slot, floor by floor
        found = False
        for floor in range(FLOORS):
            for slot in range(SLOTS):
                if parking[floor][slot] == EMPTY and found == False:
                    parking[floor][slot] = number
                    parked[number] = {"type": kind, "floor": floor, "slot": slot, "entry": entry}
                    found = True

        details = parked[number]
        print("\n--- PARKING TICKET ---")
        print("Vehicle :", number, "(" + kind + ")")
        print("Park at :", "Floor " + str(details["floor"] + 1) + ", Slot " + str(details["slot"] + 1))
        print("Entry   :", entry, ":00")

    elif choice == "2":
        # Exit a vehicle
        number = input("Vehicle number: ").strip().upper()
        if number not in parked:
            print("This vehicle is not parked here.")
            continue

        details = parked[number]
        try:
            exit_hour = int(input("Exit hour (" + str(details["entry"]) + "-22): "))
        except ValueError:
            print("Please enter a whole number.")
            continue
        if exit_hour < details["entry"] or exit_hour > CLOSE_HOUR:
            print("Hour must be from", details["entry"], "to 22.")
            continue

        # Fee: at least 1 hour, never more than the day maximum
        hours = exit_hour - details["entry"]
        if hours < 1:
            hours = 1
        fee = hours * RATES[details["type"]]
        if fee > DAY_MAX[details["type"]]:
            fee = DAY_MAX[details["type"]]

        print("\n--- PARKING RECEIPT ---")
        print("Vehicle :", number, "(" + details["type"] + ")")
        print("Slot    :", "Floor " + str(details["floor"] + 1) + ", Slot " + str(details["slot"] + 1))
        print("Time    :", details["entry"], ":00 to", exit_hour, ":00 (", hours, "hour(s) )")
        print("Rate    : Rs.", RATES[details["type"]], "per hour (day max Rs.", str(DAY_MAX[details["type"]]) + ")")
        print("FEE     : Rs.", fee)

        # Make the slot empty again and remove the vehicle
        parking[details["floor"]][details["slot"]] = EMPTY
        collection = collection + fee
        if details["type"] == "Bike":
            bikes_exited = bikes_exited + 1
        else:
            cars_exited = cars_exited + 1
        del parked[number]

    elif choice == "3":
        # Show the parking map
        print("\n========== PARKING MAP ==========")
        for floor in range(FLOORS):
            line = "Floor " + str(floor + 1) + ": "
            for slot in range(SLOTS):
                line = line + "[" + parking[floor][slot].center(12) + "]"
            print(line)
        print("Free slots:", free)

    elif choice == "4":
        # Find my vehicle
        number = input("Vehicle number: ").strip().upper()
        if number in parked:
            details = parked[number]
            print(number, "is at", "Floor " + str(details["floor"] + 1) + ", Slot " + str(details["slot"] + 1))
        else:
            print("This vehicle is not parked here.")

    elif choice == "5":
        # Close the day
        print("\n========== DAY SUMMARY ==========")
        print("Total Collection :", "Rs.", collection)
        print("Bikes Exited     :", bikes_exited)
        print("Cars Exited      :", cars_exited)
        if len(parked) == 0:
            print("All vehicles have left. Parking is empty.")
        else:
            print("Still Parked     :", len(parked))
            for number in parked:
                details = parked[number]
                print("  ", number, "(" + details["type"] + ") -",
                      "Floor " + str(details["floor"] + 1) + ", Slot " + str(details["slot"] + 1))
        print("Good night, Ravi Anna!")
        break

    else:
        print("Please choose 1 to 5.")
