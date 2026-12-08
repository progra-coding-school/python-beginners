
# Petrol Trip Cost Calculator

# The car's petrol tank size (constant)
TANK_CAPACITY = 40

destination = input("Enter destination: ")
distance = float(input("Enter one-way distance (in km): "))

# .lower() changes "Yes" or "YES" into "yes"
round_trip = input("Is it a round trip? (yes/no): ").lower()

mileage = float(input("Enter car mileage (km per litre): "))
petrol_price = float(input("Enter petrol price (Rs. per litre): "))
people = int(input("Enter number of people sharing the cost: "))

# Calculate the total distance
if round_trip == "yes":
    total_distance = distance * 2

else:
    total_distance = distance

# Calculate the petrol needed, petrol cost and share per person
petrol_needed = round(total_distance / mileage, 2)
petrol_cost = round(petrol_needed * petrol_price, 2)
share = round(petrol_cost / people, 2)

# Check whether one tank is enough
if petrol_needed > TANK_CAPACITY:
    status = "Long trip! Stop to refill petrol on the way."

else:
    status = "One full tank is enough for this trip."

print("\n----- TRIP COST REPORT -----")
print("Destination:", destination)
print("Total Distance:", total_distance, "km")
print("Petrol Needed:", petrol_needed, "litres")
print("Petrol Cost: Rs.", petrol_cost)
print("People Sharing:", people)
print("Share per Person: Rs.", share)
print("Tank Status:", status)
