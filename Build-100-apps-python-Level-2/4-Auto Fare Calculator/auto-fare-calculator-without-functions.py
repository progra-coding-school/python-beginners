
# Auto Fare Calculator

name = input("Enter passenger name: ")
distance = float(input("Enter distance travelled (in km): "))
night_ride = input("Is it a night ride? (yes/no): ")

# Calculate the normal fare
if distance <= 2:
    fare = 30

else:
    fare = 30 + ((distance - 2) * 15)

# Calculate the night charge (50% extra)
if night_ride == "yes":
    night_charge = fare * 50 / 100

else:
    night_charge = 0

# Calculate the total fare
total_fare = fare + night_charge

print("\n----- AUTO FARE RECEIPT -----")
print("Passenger Name:", name)
print("Distance:", distance, "km")
print("Normal Fare: Rs.", fare)
print("Night Charge: Rs.", night_charge)
print("Total Fare: Rs.", total_fare)
