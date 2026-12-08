
# Mobile Recharge Plan Picker

name = input("Enter your name: ")
data_needed = float(input("How much data do you need per day (GB)? "))

# Get Plan A details
print("\n--- Plan A ---")
a_price = int(input("Enter price: Rs."))
a_days = int(input("Enter validity (days): "))
a_data = float(input("Enter data per day (GB): "))

# Get Plan B details
print("\n--- Plan B ---")
b_price = int(input("Enter price: Rs."))
b_days = int(input("Enter validity (days): "))
b_data = float(input("Enter data per day (GB): "))

# Calculate the cost per day for each plan
a_cost_per_day = round(a_price / a_days, 2)
b_cost_per_day = round(b_price / b_days, 2)

# Calculate the total data for each plan
a_total_data = round(a_data * a_days, 2)
b_total_data = round(b_data * b_days, 2)

# Check whether each plan gives enough data (True or False)
a_enough = a_data >= data_needed
b_enough = b_data >= data_needed

# Pick the best plan
if a_enough and b_enough:

    if a_cost_per_day < b_cost_per_day:
        best_plan = "Plan A"
        reason = "Lower cost per day"
    elif b_cost_per_day < a_cost_per_day:
        best_plan = "Plan B"
        reason = "Lower cost per day"
    else:
        best_plan = "Any plan"
        reason = "Both plans are equal value"

elif a_enough:
    best_plan = "Plan A"
    reason = "Only Plan A gives enough data"

elif b_enough:
    best_plan = "Plan B"
    reason = "Only Plan B gives enough data"

else:
    best_plan = "None"
    reason = "Neither plan has enough data. Look for a bigger plan."

print("\n----- RECHARGE PLAN REPORT -----")
print("User:", name)
print("Data Needed:", data_needed, "GB per day")

print("\nPlan A: Rs.", a_price, "for", a_days, "days,", a_data, "GB/day")
print("  Total Data:", a_total_data, "GB")
print("  Cost per Day: Rs.", a_cost_per_day)
print("  Enough Data:", a_enough)

print("\nPlan B: Rs.", b_price, "for", b_days, "days,", b_data, "GB/day")
print("  Total Data:", b_total_data, "GB")
print("  Cost per Day: Rs.", b_cost_per_day)
print("  Enough Data:", b_enough)

print("\nBest Plan:", best_plan)
print("Reason:", reason)
