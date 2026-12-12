
# Auto vs Bus vs Metro Chooser Using Functions

# Settings (constants)
MAX_DISTANCE = 50
MAX_PEOPLE = 6
PEOPLE_PER_AUTO = 3


def get_modes():

    # Details of each mode of travel
    modes = [
        {"name": "Auto",  "speed": 25, "rush_speed": 15, "wait": 5,  "walk": 0},
        {"name": "Bus",   "speed": 20, "rush_speed": 12, "wait": 10, "walk": 5},
        {"name": "Metro", "speed": 35, "rush_speed": 35, "wait": 5,  "walk": 10}
    ]
    return modes


def get_distance():
    while True:
        try:
            distance = float(input("Distance in km (up to 50): "))
            if 0 < distance <= MAX_DISTANCE:
                return distance
            print("Distance must be more than 0 and up to 50 km.")
        except ValueError:
            print("Please enter a number.")


def get_people():
    while True:
        try:
            people = int(input("Number of people (1-6): "))
            if 1 <= people <= MAX_PEOPLE:
                return people
            print("Please enter 1 to 6 people.")
        except ValueError:
            print("Please enter a whole number.")


def get_rush():
    while True:
        rush = input("Is it rush hour? (y/n): ").strip().lower()
        if rush == "y" or rush == "n":
            return rush
        print("Please type y or n.")


def get_budget():
    while True:
        try:
            budget = float(input("Budget for the group: Rs."))
            if budget > 0:
                return budget
            print("Budget must be more than 0.")
        except ValueError:
            print("Please enter a number.")


def auto_cost(distance, people):
    autos = (people + PEOPLE_PER_AUTO - 1) // PEOPLE_PER_AUTO
    if distance <= 2:
        fare_per_auto = 30
    else:
        fare_per_auto = 30 + (distance - 2) * 15
    return fare_per_auto * autos


def bus_cost(distance, people):
    if distance <= 5:
        ticket = 10
    elif distance <= 15:
        ticket = 20
    else:
        ticket = 30
    return ticket * people


def metro_cost(distance, people):
    if distance <= 2:
        ticket = 10
    elif distance <= 5:
        ticket = 20
    elif distance <= 12:
        ticket = 30
    elif distance <= 21:
        ticket = 40
    else:
        ticket = 50
    return ticket * people


def travel_time(mode, distance, is_rush):
    if is_rush:
        speed = mode["rush_speed"]
    else:
        speed = mode["speed"]
    return distance / speed * 60 + mode["wait"] + mode["walk"]


def calculate_all(modes, distance, people, is_rush):

    # Adds "cost" and "time" to each mode
    for mode in modes:
        if mode["name"] == "Auto":
            cost = auto_cost(distance, people)
        elif mode["name"] == "Bus":
            cost = bus_cost(distance, people)
        else:
            cost = metro_cost(distance, people)

        mode["cost"] = int(cost + 0.5)        # nearest rupee (0.5 goes up)
        mode["time"] = int(travel_time(mode, distance, is_rush) + 0.5)  # nearest minute


def find_cheapest_and_fastest(modes):
    cheapest = modes[0]
    fastest = modes[0]
    for mode in modes:
        if mode["cost"] < cheapest["cost"]:
            cheapest = mode
        if mode["time"] < fastest["time"]:
            fastest = mode
    return cheapest, fastest


def find_recommended(modes, budget):

    # The fastest mode within the budget (None if nothing fits)
    recommended = None
    for mode in modes:
        if mode["cost"] <= budget:
            if recommended is None or mode["time"] < recommended["time"]:
                recommended = mode
    return recommended


def display_report(name, distance, people, rush, budget, modes,
                   cheapest, fastest, recommended):
    print("\n----- TRAVEL COMPARISON -----")
    print("Traveller:", name)
    print("Distance:", distance, "km | People:", people, "| Rush Hour:", rush.upper(), "| Budget: Rs.", budget)
    print()

    for mode in modes:
        if mode["cost"] <= budget:
            fits = "Fits budget"
        else:
            fits = "Over budget"
        print(mode["name"], "| Cost: Rs.", mode["cost"], "| Time:", mode["time"], "min |", fits)

    print("\nCheapest:", cheapest["name"], "(Rs.", cheapest["cost"], ")")
    print("Fastest :", fastest["name"], "(", fastest["time"], "min )")

    if recommended is None:
        print("Recommendation: Nothing fits your budget. The cheapest is",
              cheapest["name"], "at Rs.", cheapest["cost"])
    else:
        print("Recommendation: Take the", recommended["name"].upper(), "-",
              recommended["time"], "min for Rs.", recommended["cost"])


# Main Program

modes = get_modes()

print("----- AUTO vs BUS vs METRO CHOOSER -----")
name = input("Enter your name: ")
distance = get_distance()
people = get_people()
rush = get_rush()
budget = get_budget()

calculate_all(modes, distance, people, rush == "y")

cheapest, fastest = find_cheapest_and_fastest(modes)

recommended = find_recommended(modes, budget)

display_report(name, distance, people, rush, budget, modes,
               cheapest, fastest, recommended)
