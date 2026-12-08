
# Mobile Recharge Plan Picker Using Functions

def get_user_need():
    name = input("Enter your name: ")
    data_needed = float(input("How much data do you need per day (GB)? "))
    return name, data_needed


def get_plan(plan_name):
    print("\n---", plan_name, "---")
    price = int(input("Enter price: Rs."))
    days = int(input("Enter validity (days): "))
    data_per_day = float(input("Enter data per day (GB): "))
    return price, days, data_per_day


def calculate_cost_per_day(price, days):
    cost_per_day = round(price / days, 2)
    return cost_per_day


def calculate_total_data(data_per_day, days):
    total_data = round(data_per_day * days, 2)
    return total_data


def is_data_enough(data_per_day, data_needed):
    enough = data_per_day >= data_needed
    return enough


def choose_best_plan(a_enough, b_enough, a_cost, b_cost):

    if a_enough and b_enough:

        if a_cost < b_cost:
            best_plan = "Plan A"
            reason = "Lower cost per day"
        elif b_cost < a_cost:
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

    return best_plan, reason


def display_plan(plan_name, price, days, data_per_day,
                 total_data, cost_per_day, enough):
    print("\n" + plan_name + ": Rs.", price, "for", days, "days,", data_per_day, "GB/day")
    print("  Total Data:", total_data, "GB")
    print("  Cost per Day: Rs.", cost_per_day)
    print("  Enough Data:", enough)


# Main Program

name, data_needed = get_user_need()

a_price, a_days, a_data = get_plan("Plan A")
b_price, b_days, b_data = get_plan("Plan B")

a_cost_per_day = calculate_cost_per_day(a_price, a_days)
b_cost_per_day = calculate_cost_per_day(b_price, b_days)

a_total_data = calculate_total_data(a_data, a_days)
b_total_data = calculate_total_data(b_data, b_days)

a_enough = is_data_enough(a_data, data_needed)
b_enough = is_data_enough(b_data, data_needed)

best_plan, reason = choose_best_plan(a_enough, b_enough,
                                     a_cost_per_day, b_cost_per_day)

print("\n----- RECHARGE PLAN REPORT -----")
print("User:", name)
print("Data Needed:", data_needed, "GB per day")

display_plan("Plan A", a_price, a_days, a_data, a_total_data, a_cost_per_day, a_enough)
display_plan("Plan B", b_price, b_days, b_data, b_total_data, b_cost_per_day, b_enough)

print("\nBest Plan:", best_plan)
print("Reason:", reason)
