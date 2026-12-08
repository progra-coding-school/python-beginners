
# Electricity Saver Using Functions

# Constants
RATE_PER_UNIT = 6
DAYS_IN_MONTH = 30


def get_appliance(appliance_number):
    name = input("\nEnter appliance " + str(appliance_number) + " name: ")
    watts = int(input("Power of " + name + " (watts): "))
    hours = float(input("Hours " + name + " is used per day: "))
    return name, watts, hours


def calculate_monthly_units(watts, hours):
    # 1 unit = 1000 watts used for 1 hour
    units = round(watts * hours / 1000 * DAYS_IN_MONTH, 2)
    return units


def calculate_cost(units):
    cost = round(units * RATE_PER_UNIT, 2)
    return cost


def find_biggest_user(name1, units1, watts1,
                      name2, units2, watts2,
                      name3, units3, watts3):

    if units1 >= units2 and units1 >= units3:
        biggest_name = name1
        biggest_watts = watts1

    elif units2 >= units3:
        biggest_name = name2
        biggest_watts = watts2

    else:
        biggest_name = name3
        biggest_watts = watts3

    return biggest_name, biggest_watts


def calculate_saving(watts):
    # Saving if the appliance runs 1 hour less every day
    units_saved = round(watts * 1 / 1000 * DAYS_IN_MONTH, 2)
    money_saved = round(units_saved * RATE_PER_UNIT, 2)
    return units_saved, money_saved


def get_usage_status(total_units):

    if total_units > 300:
        status = "High usage! Switch off what you are not using."

    elif total_units > 150:
        status = "Moderate usage. You can still save more."

    else:
        status = "Great! Your home is an electricity saver."

    return status


def display_appliance(name, watts, hours, units, cost):
    print(name, ":", watts, "W x", hours, "hrs/day =", units, "units/month = Rs.", cost)


# Main Program

family = input("Enter family name: ")

name1, watts1, hours1 = get_appliance(1)
name2, watts2, hours2 = get_appliance(2)
name3, watts3, hours3 = get_appliance(3)

units1 = calculate_monthly_units(watts1, hours1)
units2 = calculate_monthly_units(watts2, hours2)
units3 = calculate_monthly_units(watts3, hours3)

cost1 = calculate_cost(units1)
cost2 = calculate_cost(units2)
cost3 = calculate_cost(units3)

total_units = round(units1 + units2 + units3, 2)
total_cost = round(cost1 + cost2 + cost3, 2)

biggest_name, biggest_watts = find_biggest_user(name1, units1, watts1,
                                                name2, units2, watts2,
                                                name3, units3, watts3)

units_saved, money_saved = calculate_saving(biggest_watts)

status = get_usage_status(total_units)

print("\n----- ELECTRICITY SAVER REPORT:", family, "-----")
display_appliance(name1, watts1, hours1, units1, cost1)
display_appliance(name2, watts2, hours2, units2, cost2)
display_appliance(name3, watts3, hours3, units3, cost3)
print("\nTotal:", total_units, "units/month = Rs.", total_cost)
print("Biggest User:", biggest_name)
print("Saving Tip: Use the", biggest_name, "1 hour less every day and save",
      units_saved, "units = Rs.", money_saved, "every month!")
print("Status:", status)
