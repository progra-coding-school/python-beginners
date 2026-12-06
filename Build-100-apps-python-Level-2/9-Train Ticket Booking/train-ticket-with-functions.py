
# Train Ticket Booking Using Functions (Chennai to Bengaluru)

def get_passenger_details():
    name = input("Enter passenger name: ")
    age = int(input("Enter passenger age: "))
    travel_class = input("Enter travel class (sleeper/3ac/2ac): ")
    student = input("Are you a student? (yes/no): ")
    return name, age, travel_class, student


def get_base_fare(travel_class):

    if travel_class == "sleeper":
        base_fare = 300

    elif travel_class == "3ac":
        base_fare = 800

    elif travel_class == "2ac":
        base_fare = 1150

    else:
        travel_class = "Invalid Class"
        base_fare = 0

    return travel_class, base_fare


def get_concession(age, student):

    if age < 5:
        concession_type = "Free (Below 5)"
        concession_percent = 100

    elif age <= 12:
        concession_type = "Child"
        concession_percent = 50

    elif age >= 60 or student == "yes":
        concession_type = "Senior / Student"
        concession_percent = 25

    else:
        concession_type = "None"
        concession_percent = 0

    return concession_type, concession_percent


def calculate_concession_amount(base_fare, concession_percent):
    concession_amount = base_fare * concession_percent / 100
    return concession_amount


def display_ticket(name, age, travel_class, base_fare,
                   concession_type, concession_amount, final_fare):
    print("\n----- TRAIN TICKET -----")
    print("Route: Chennai to Bengaluru")
    print("Passenger Name:", name)
    print("Age:", age)
    print("Class:", travel_class)
    print("Base Fare: Rs.", base_fare)
    print("Concession:", concession_type, "- Rs.", concession_amount)
    print("Final Fare: Rs.", final_fare)


# Main Program

name, age, travel_class, student = get_passenger_details()

travel_class, base_fare = get_base_fare(travel_class)

concession_type, concession_percent = get_concession(age, student)

concession_amount = calculate_concession_amount(base_fare, concession_percent)

final_fare = base_fare - concession_amount

display_ticket(name, age, travel_class, base_fare,
               concession_type, concession_amount, final_fare)
