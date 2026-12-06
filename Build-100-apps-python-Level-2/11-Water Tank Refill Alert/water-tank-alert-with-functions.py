
# Water Tank Refill Alert Using Functions

def get_tank_details():
    name = input("Enter house owner name: ")
    capacity = int(input("Enter tank capacity (in litres): "))
    current_water = int(input("Enter water currently in the tank (in litres): "))
    motor_speed = int(input("Enter motor speed (litres per minute): "))
    return name, capacity, current_water, motor_speed


def calculate_percentage_full(current_water, capacity):
    percentage_full = round(current_water / capacity * 100, 1)
    return percentage_full


def calculate_water_needed(current_water, capacity):

    if current_water >= capacity:
        water_needed = 0

    else:
        water_needed = capacity - current_water

    return water_needed


def calculate_fill_time(water_needed, motor_speed):
    total_minutes = round(water_needed / motor_speed)
    hours = total_minutes // 60
    minutes = total_minutes % 60
    return hours, minutes


def get_tank_status(percentage_full):

    if percentage_full >= 90:
        status = "Tank Full! Switch OFF the motor."

    elif percentage_full >= 50:
        status = "Enough water for today."

    elif percentage_full >= 20:
        status = "Water Low. Switch ON the motor soon."

    else:
        status = "Danger! Tank almost empty. Switch ON the motor NOW!"

    return status


def display_report(name, capacity, current_water, percentage_full,
                   water_needed, hours, minutes, status):
    print("\n----- WATER TANK REPORT -----")
    print("Owner:", name)
    print("Tank Capacity:", capacity, "litres")
    print("Current Water:", current_water, "litres")
    print("Tank Level:", percentage_full, "%")
    print("Water Needed:", water_needed, "litres")
    print("Time to Fill:", hours, "hour(s)", minutes, "minute(s)")
    print("Status:", status)


# Main Program

name, capacity, current_water, motor_speed = get_tank_details()

percentage_full = calculate_percentage_full(current_water, capacity)

water_needed = calculate_water_needed(current_water, capacity)

hours, minutes = calculate_fill_time(water_needed, motor_speed)

status = get_tank_status(percentage_full)

display_report(name, capacity, current_water, percentage_full,
               water_needed, hours, minutes, status)
