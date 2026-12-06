
# Water Tank Refill Alert

name = input("Enter house owner name: ")
capacity = int(input("Enter tank capacity (in litres): "))
current_water = int(input("Enter water currently in the tank (in litres): "))
motor_speed = int(input("Enter motor speed (litres per minute): "))

# Calculate how full the tank is
percentage_full = round(current_water / capacity * 100, 1)

# Calculate the water needed to fill the tank (never less than 0)
if current_water >= capacity:
    water_needed = 0

else:
    water_needed = capacity - current_water

# Calculate the time to fill, then convert minutes into hours and minutes
total_minutes = round(water_needed / motor_speed)
hours = total_minutes // 60
minutes = total_minutes % 60

# Decide the tank status
if percentage_full >= 90:
    status = "Tank Full! Switch OFF the motor."

elif percentage_full >= 50:
    status = "Enough water for today."

elif percentage_full >= 20:
    status = "Water Low. Switch ON the motor soon."

else:
    status = "Danger! Tank almost empty. Switch ON the motor NOW!"

print("\n----- WATER TANK REPORT -----")
print("Owner:", name)
print("Tank Capacity:", capacity, "litres")
print("Current Water:", current_water, "litres")
print("Tank Level:", percentage_full, "%")
print("Water Needed:", water_needed, "litres")
print("Time to Fill:", hours, "hour(s)", minutes, "minute(s)")
print("Status:", status)
