
# Auto Fare Calculator Using Functions

def get_ride_details():
    name = input("Enter passenger name: ")
    distance = float(input("Enter distance travelled (in km): "))
    night_ride = input("Is it a night ride? (yes/no): ")
    return name, distance, night_ride


def calculate_fare(distance):

    if distance <= 2:
        fare = 30

    else:
        fare = 30 + ((distance - 2) * 15)

    return fare


def calculate_night_charge(fare, night_ride):

    if night_ride == "yes":
        night_charge = fare * 50 / 100

    else:
        night_charge = 0

    return night_charge


def display_receipt(name, distance, fare, night_charge, total_fare):
    print("\n----- AUTO FARE RECEIPT -----")
    print("Passenger Name:", name)
    print("Distance:", distance, "km")
    print("Normal Fare: Rs.", fare)
    print("Night Charge: Rs.", night_charge)
    print("Total Fare: Rs.", total_fare)


# Main Program

name, distance, night_ride = get_ride_details()

fare = calculate_fare(distance)

night_charge = calculate_night_charge(fare, night_ride)

total_fare = fare + night_charge

display_receipt(name, distance, fare, night_charge, total_fare)
