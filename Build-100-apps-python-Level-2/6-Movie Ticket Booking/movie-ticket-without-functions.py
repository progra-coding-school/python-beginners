
# Movie Ticket Booking

name = input("Enter your name: ")
age = int(input("Enter your age: "))
day = input("Is the show on a weekday or weekend? (weekday/weekend): ")
popcorn = input("Do you want a popcorn combo? (yes/no): ")

# Find the ticket category and price based on age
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

# Weekend charge only if it is a weekend AND the ticket is not free
if day == "weekend" and ticket_price > 0:
    weekend_charge = 50

else:
    weekend_charge = 0

# Popcorn combo
if popcorn == "yes":
    popcorn_cost = 150

else:
    popcorn_cost = 0

# Calculate the total amount
total = ticket_price + weekend_charge + popcorn_cost

print("\n----- MOVIE TICKET -----")
print("Name:", name)
print("Age:", age)
print("Category:", category)
print("Ticket Price: Rs.", ticket_price)
print("Weekend Charge: Rs.", weekend_charge)
print("Popcorn Combo: Rs.", popcorn_cost)
print("Total Amount: Rs.", total)
