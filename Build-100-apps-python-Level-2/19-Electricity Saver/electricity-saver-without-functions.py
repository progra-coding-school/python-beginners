
# Electricity Saver

# Constants
RATE_PER_UNIT = 6
DAYS_IN_MONTH = 30

family = input("Enter family name: ")

# Get the three appliances
name1 = input("\nEnter appliance 1 name: ")
watts1 = int(input("Power of " + name1 + " (watts): "))
hours1 = float(input("Hours " + name1 + " is used per day: "))

name2 = input("\nEnter appliance 2 name: ")
watts2 = int(input("Power of " + name2 + " (watts): "))
hours2 = float(input("Hours " + name2 + " is used per day: "))

name3 = input("\nEnter appliance 3 name: ")
watts3 = int(input("Power of " + name3 + " (watts): "))
hours3 = float(input("Hours " + name3 + " is used per day: "))

# Units per month for each appliance (1 unit = 1000 watts for 1 hour)
units1 = round(watts1 * hours1 / 1000 * DAYS_IN_MONTH, 2)
units2 = round(watts2 * hours2 / 1000 * DAYS_IN_MONTH, 2)
units3 = round(watts3 * hours3 / 1000 * DAYS_IN_MONTH, 2)

# Cost per month for each appliance
cost1 = round(units1 * RATE_PER_UNIT, 2)
cost2 = round(units2 * RATE_PER_UNIT, 2)
cost3 = round(units3 * RATE_PER_UNIT, 2)

# Totals
total_units = round(units1 + units2 + units3, 2)
total_cost = round(cost1 + cost2 + cost3, 2)

# Find the biggest electricity user
if units1 >= units2 and units1 >= units3:
    biggest_name = name1
    biggest_watts = watts1

elif units2 >= units3:
    biggest_name = name2
    biggest_watts = watts2

else:
    biggest_name = name3
    biggest_watts = watts3

# Saving if the biggest user runs 1 hour less every day
units_saved = round(biggest_watts * 1 / 1000 * DAYS_IN_MONTH, 2)
money_saved = round(units_saved * RATE_PER_UNIT, 2)

# Decide the usage status
if total_units > 300:
    status = "High usage! Switch off what you are not using."

elif total_units > 150:
    status = "Moderate usage. You can still save more."

else:
    status = "Great! Your home is an electricity saver."

print("\n----- ELECTRICITY SAVER REPORT:", family, "-----")
print(name1, ":", watts1, "W x", hours1, "hrs/day =", units1, "units/month = Rs.", cost1)
print(name2, ":", watts2, "W x", hours2, "hrs/day =", units2, "units/month = Rs.", cost2)
print(name3, ":", watts3, "W x", hours3, "hrs/day =", units3, "units/month = Rs.", cost3)
print("\nTotal:", total_units, "units/month = Rs.", total_cost)
print("Biggest User:", biggest_name)
print("Saving Tip: Use the", biggest_name, "1 hour less every day and save",
      units_saved, "units = Rs.", money_saved, "every month!")
print("Status:", status)
