
# Auto vs Bus vs Metro Chooser

# Settings (constants)
MAX_DISTANCE = 50
MAX_PEOPLE = 6
PEOPLE_PER_AUTO = 3

# Details of each mode of travel
modes = [
    {"name": "Auto",  "speed": 25, "rush_speed": 15, "wait": 5,  "walk": 0},
    {"name": "Bus",   "speed": 20, "rush_speed": 12, "wait": 10, "walk": 5},
    {"name": "Metro", "speed": 35, "rush_speed": 35, "wait": 5,  "walk": 10}
]

print("----- AUTO vs BUS vs METRO CHOOSER -----")
name = input("Enter your name: ")

# Distance
while True:
    try:
        distance = float(input("Distance in km (up to 50): "))
        if 0 < distance <= MAX_DISTANCE:
            break
        print("Distance must be more than 0 and up to 50 km.")
    except ValueError:
        print("Please enter a number.")

# Number of people
while True:
    try:
        people = int(input("Number of people (1-6): "))
        if 1 <= people <= MAX_PEOPLE:
            break
        print("Please enter 1 to 6 people.")
    except ValueError:
        print("Please enter a whole number.")

# Rush hour
while True:
    rush = input("Is it rush hour? (y/n): ").strip().lower()
    if rush == "y" or rush == "n":
        break
    print("Please type y or n.")

is_rush = rush == "y"

# Budget
while True:
    try:
        budget = float(input("Budget for the group: Rs."))
        if budget > 0:
            break
        print("Budget must be more than 0.")
    except ValueError:
        print("Please enter a number.")


# Calculate the cost and time for each mode
for mode in modes:

    # Cost
    if mode["name"] == "Auto":
        autos = (people + PEOPLE_PER_AUTO - 1) // PEOPLE_PER_AUTO
        if distance <= 2:
            fare_per_auto = 30
        else:
            fare_per_auto = 30 + (distance - 2) * 15
        cost = fare_per_auto * autos

    elif mode["name"] == "Bus":
        if distance <= 5:
            ticket = 10
        elif distance <= 15:
            ticket = 20
        else:
            ticket = 30
        cost = ticket * people

    else:   # Metro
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
        cost = ticket * people

    # Time
    if is_rush:
        speed = mode["rush_speed"]
    else:
        speed = mode["speed"]

    time_taken = distance / speed * 60 + mode["wait"] + mode["walk"]

    mode["cost"] = int(cost + 0.5)        # nearest rupee (0.5 goes up)
    mode["time"] = int(time_taken + 0.5)  # nearest minute


# Cheapest and fastest
cheapest = modes[0]
fastest = modes[0]

for mode in modes:
    if mode["cost"] < cheapest["cost"]:
        cheapest = mode
    if mode["time"] < fastest["time"]:
        fastest = mode

# Recommended: the fastest mode within the budget
recommended = None
for mode in modes:
    if mode["cost"] <= budget:
        if recommended is None or mode["time"] < recommended["time"]:
            recommended = mode


# Report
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
