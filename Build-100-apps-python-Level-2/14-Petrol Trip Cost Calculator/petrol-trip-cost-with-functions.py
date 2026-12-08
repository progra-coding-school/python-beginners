
# Petrol Trip Cost Calculator Using Functions

# The car's petrol tank size (constant)
TANK_CAPACITY = 40


def get_trip_details():
    destination = input("Enter destination: ")
    distance = float(input("Enter one-way distance (in km): "))

    # .lower() changes "Yes" or "YES" into "yes"
    round_trip = input("Is it a round trip? (yes/no): ").lower()

    mileage = float(input("Enter car mileage (km per litre): "))
    petrol_price = float(input("Enter petrol price (Rs. per litre): "))
    people = int(input("Enter number of people sharing the cost: "))
    return destination, distance, round_trip, mileage, petrol_price, people


def calculate_total_distance(distance, round_trip):

    if round_trip == "yes":
        total_distance = distance * 2

    else:
        total_distance = distance

    return total_distance


def calculate_petrol_needed(total_distance, mileage):
    petrol_needed = round(total_distance / mileage, 2)
    return petrol_needed


def calculate_petrol_cost(petrol_needed, petrol_price):
    petrol_cost = round(petrol_needed * petrol_price, 2)
    return petrol_cost


def calculate_share(petrol_cost, people):
    share = round(petrol_cost / people, 2)
    return share


def check_tank(petrol_needed):

    if petrol_needed > TANK_CAPACITY:
        status = "Long trip! Stop to refill petrol on the way."

    else:
        status = "One full tank is enough for this trip."

    return status


def display_report(destination, total_distance, petrol_needed,
                   petrol_cost, people, share, status):
    print("\n----- TRIP COST REPORT -----")
    print("Destination:", destination)
    print("Total Distance:", total_distance, "km")
    print("Petrol Needed:", petrol_needed, "litres")
    print("Petrol Cost: Rs.", petrol_cost)
    print("People Sharing:", people)
    print("Share per Person: Rs.", share)
    print("Tank Status:", status)


# Main Program

destination, distance, round_trip, mileage, petrol_price, people = get_trip_details()

total_distance = calculate_total_distance(distance, round_trip)

petrol_needed = calculate_petrol_needed(total_distance, mileage)

petrol_cost = calculate_petrol_cost(petrol_needed, petrol_price)

share = calculate_share(petrol_cost, people)

status = check_tank(petrol_needed)

display_report(destination, total_distance, petrol_needed,
               petrol_cost, people, share, status)
