
# Cycle Rental Shop

# A constant: a value that never changes in the program (written in CAPITALS)
DEPOSIT = 200

# Show the menu
print("----- RAJU ANNA'S CYCLE RENTAL -----")
print("1. Kids Cycle    - Rs. 10 per hour")
print("2. Normal Cycle  - Rs. 20 per hour")
print("3. Gear Cycle    - Rs. 40 per hour")
print("Deposit: Rs.", DEPOSIT)

name = input("\nEnter customer name: ")
choice = int(input("Enter cycle number (1-3): "))
hours_booked = int(input("Enter hours booked: "))
hours_used = int(input("Enter hours actually used: "))

# Find the cycle type and rate from the menu number
if choice == 1:
    cycle = "Kids Cycle"
    rate = 10

elif choice == 2:
    cycle = "Normal Cycle"
    rate = 20

elif choice == 3:
    cycle = "Gear Cycle"
    rate = 40

else:
    cycle = "Invalid Choice"
    rate = 0

# Calculate the rent
rent = rate * hours_booked

# Calculate the late hours and late fine (late hours cost double)
if hours_used > hours_booked:
    late_hours = hours_used - hours_booked

else:
    late_hours = 0

late_fine = late_hours * rate * 2

# Check how much of the deposit is refunded
if late_hours == 0:
    refund = DEPOSIT
    extra_to_pay = 0
    status = "Returned on time. Full deposit refunded!"

elif late_fine <= DEPOSIT:
    refund = DEPOSIT - late_fine
    extra_to_pay = 0
    status = "Late return. Fine cut from deposit."

else:
    refund = 0
    extra_to_pay = late_fine - DEPOSIT
    status = "Late return. Fine is more than deposit!"

# Calculate the total cost of the ride
total_cost = rent + late_fine

print("\n----- CYCLE RENTAL RECEIPT -----")
print("Customer:", name)
print("Cycle:", cycle)
print("Hours Booked:", hours_booked, "| Hours Used:", hours_used)
print("Rent: Rs.", rent)
print("Deposit Paid: Rs.", DEPOSIT)
print("Late Hours:", late_hours)
print("Late Fine: Rs.", late_fine)
print("Deposit Refund: Rs.", refund)
print("Extra to Pay: Rs.", extra_to_pay)
print("Total Cost of Ride: Rs.", total_cost)
print("Status:", status)
