
# Movie Ticket Booking Using Functions

def get_booking_details():
    name = input("Enter your name: ")
    age = int(input("Enter your age: "))
    day = input("Is the show on a weekday or weekend? (weekday/weekend): ")
    popcorn = input("Do you want a popcorn combo? (yes/no): ")
    return name, age, day, popcorn


def get_ticket_price(age):

    if age < 3:
        category = "Infant"
        ticket_price = 0

    elif age <= 12:
        category = "Child"
        ticket_price = 100

    elif age >= 60:
        category = "Senior"
        ticket_price = 120

    else:
        category = "Adult"
        ticket_price = 200

    return category, ticket_price


def calculate_weekend_charge(day, ticket_price):

    if day == "weekend" and ticket_price > 0:
        weekend_charge = 50

    else:
        weekend_charge = 0

    return weekend_charge


def calculate_popcorn_cost(popcorn):

    if popcorn == "yes":
        popcorn_cost = 150

    else:
        popcorn_cost = 0

    return popcorn_cost


def display_ticket(name, age, category, ticket_price,
                   weekend_charge, popcorn_cost, total):
    print("\n----- MOVIE TICKET -----")
    print("Name:", name)
    print("Age:", age)
    print("Category:", category)
    print("Ticket Price: Rs.", ticket_price)
    print("Weekend Charge: Rs.", weekend_charge)
    print("Popcorn Combo: Rs.", popcorn_cost)
    print("Total Amount: Rs.", total)


# Main Program

name, age, day, popcorn = get_booking_details()

category, ticket_price = get_ticket_price(age)

weekend_charge = calculate_weekend_charge(day, ticket_price)

popcorn_cost = calculate_popcorn_cost(popcorn)

total = ticket_price + weekend_charge + popcorn_cost

display_ticket(name, age, category, ticket_price,
               weekend_charge, popcorn_cost, total)
