
# Mall Parking Manager Using Functions

# Settings (constants)
FLOORS = 3
SLOTS = 4
OPEN_HOUR = 9
CLOSE_HOUR = 22
RATES = {"Bike": 20, "Car": 40}         # Rs. per hour
DAY_MAX = {"Bike": 100, "Car": 200}     # Fee never goes above this
EMPTY = "--"


def create_parking():

    # 2D list: parking[floor][slot], all empty
    parking = []
    for floor in range(FLOORS):
        row = []
        for slot in range(SLOTS):
            row.append(EMPTY)
        parking.append(row)
    return parking


def count_free(parking):
    free = 0
    for floor in range(FLOORS):
        for slot in range(SLOTS):
            if parking[floor][slot] == EMPTY:
                free = free + 1
    return free


def find_free_slot(parking):

    # Returns the FIRST free floor and slot, or None, None if full
    for floor in range(FLOORS):
        for slot in range(SLOTS):
            if parking[floor][slot] == EMPTY:
                return floor, slot
    return None, None


def show_menu(free):
    print("\n=== MENU ===  (Free slots:", free, "of", FLOORS * SLOTS, ")")
    print("1. Park a vehicle")
    print("2. Exit a vehicle")
    print("3. Show the parking map")
    print("4. Find my vehicle")
    print("5. Close the day")
    return input("Choose 1-5: ").strip()


def get_hour(question, lowest, highest):

    # Returns a whole number from lowest to highest, or None if wrong
    try:
        hour = int(input(question))
    except ValueError:
        print("Please enter a whole number.")
        return None
    if hour < lowest or hour > highest:
        print("Hour must be from", lowest, "to", str(highest) + ".")
        return None
    return hour


def place(floor, slot):

    # Floor and slot as people count them (from 1, not 0)
    return "Floor " + str(floor + 1) + ", Slot " + str(slot + 1)


def park_vehicle(parking, parked):
    floor, slot = find_free_slot(parking)
    if floor is None:
        print("Sorry, parking is FULL!")
        return

    number = input("Vehicle number: ").strip().upper()
    if number == "":
        print("Vehicle number cannot be empty.")
        return
    if number in parked:
        print("This vehicle is already parked.")
        return

    kind = input("Type (B = bike, C = car): ").strip().upper()
    if kind == "B":
        kind = "Bike"
    elif kind == "C":
        kind = "Car"
    else:
        print("Please type B or C.")
        return

    entry = get_hour("Entry hour (9-21): ", OPEN_HOUR, CLOSE_HOUR - 1)
    if entry is None:
        return

    parking[floor][slot] = number
    parked[number] = {"type": kind, "floor": floor, "slot": slot, "entry": entry}

    print("\n--- PARKING TICKET ---")
    print("Vehicle :", number, "(" + kind + ")")
    print("Park at :", place(floor, slot))
    print("Entry   :", entry, ":00")


def calculate_fee(kind, entry, exit_hour):

    # At least 1 hour, never more than the day maximum
    hours = exit_hour - entry
    if hours < 1:
        hours = 1
    fee = hours * RATES[kind]
    if fee > DAY_MAX[kind]:
        fee = DAY_MAX[kind]
    return hours, fee


def exit_vehicle(parking, parked):

    # Returns the fee and the vehicle type, or 0, "" if nothing exited
    number = input("Vehicle number: ").strip().upper()
    if number not in parked:
        print("This vehicle is not parked here.")
        return 0, ""

    details = parked[number]
    exit_hour = get_hour("Exit hour (" + str(details["entry"]) + "-22): ", details["entry"], CLOSE_HOUR)
    if exit_hour is None:
        return 0, ""

    hours, fee = calculate_fee(details["type"], details["entry"], exit_hour)

    print("\n--- PARKING RECEIPT ---")
    print("Vehicle :", number, "(" + details["type"] + ")")
    print("Slot    :", place(details["floor"], details["slot"]))
    print("Time    :", details["entry"], ":00 to", exit_hour, ":00 (", hours, "hour(s) )")
    print("Rate    : Rs.", RATES[details["type"]], "per hour (day max Rs.", str(DAY_MAX[details["type"]]) + ")")
    print("FEE     : Rs.", fee)

    # Make the slot empty again and remove the vehicle
    parking[details["floor"]][details["slot"]] = EMPTY
    del parked[number]
    return fee, details["type"]


def show_map(parking):
    print("\n========== PARKING MAP ==========")
    for floor in range(FLOORS):
        line = "Floor " + str(floor + 1) + ": "
        for slot in range(SLOTS):
            line = line + "[" + parking[floor][slot].center(12) + "]"
        print(line)
    print("Free slots:", count_free(parking))


def find_vehicle(parked):
    number = input("Vehicle number: ").strip().upper()
    if number in parked:
        details = parked[number]
        print(number, "is at", place(details["floor"], details["slot"]))
    else:
        print("This vehicle is not parked here.")


def show_summary(collection, bikes_exited, cars_exited, parked):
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
            print("  ", number, "(" + details["type"] + ") -", place(details["floor"], details["slot"]))
    print("Good night, Ravi Anna!")


# Main Program

print("----- EXPRESS AVENUE MALL PARKING -----")

parking = create_parking()
parked = {}

collection = 0
bikes_exited = 0
cars_exited = 0

while True:
    choice = show_menu(count_free(parking))

    if choice == "1":
        park_vehicle(parking, parked)
    elif choice == "2":
        fee, kind = exit_vehicle(parking, parked)
        collection = collection + fee
        if kind == "Bike":
            bikes_exited = bikes_exited + 1
        elif kind == "Car":
            cars_exited = cars_exited + 1
    elif choice == "3":
        show_map(parking)
    elif choice == "4":
        find_vehicle(parked)
    elif choice == "5":
        show_summary(collection, bikes_exited, cars_exited, parked)
        break
    else:
        print("Please choose 1 to 5.")
