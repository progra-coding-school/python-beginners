
# Pocket Money Splitter

# The plan: category -> percentage of pocket money
plan = {
    "Savings": 30,
    "Snacks": 20,
    "Books & Stationery": 20,
    "Fun & Games": 20,
    "Gifts & Sharing": 10
}

SAVINGS = "Savings"

# Check the plan adds up to 100%
total_percent = 0
for category in plan:
    total_percent = total_percent + plan[category]

if total_percent != 100:
    print("The plan adds up to", total_percent, "% - it must be 100%!")
    exit()

print("----- POCKET MONEY SPLITTER -----")
name = input("Enter your name: ")

# Get the pocket money (must be a positive number)
while True:
    try:
        pocket_money = float(input("Enter your monthly pocket money: Rs."))
        if pocket_money > 0:
            break
        print("Pocket money must be more than 0.")
    except ValueError:
        print("Please enter a number.")

# Budget for each category
print("\nYour plan for this month:")
budgets = {}
for category in plan:
    budgets[category] = pocket_money * plan[category] / 100
    print("  ", category, "(", plan[category], "% ) : Rs.", budgets[category])

# Ask what was actually spent / saved
print("\nEnd of the month! Enter what you actually used.")
actuals = {}
for category in plan:

    if category == SAVINGS:
        question = "  How much did you SAVE? Rs."
    else:
        question = "  How much did you spend on " + category + "? Rs."

    while True:
        try:
            amount = float(input(question))
            if amount >= 0:
                break
            print("Amount cannot be negative.")
        except ValueError:
            print("Please enter a number.")

    actuals[category] = amount

# Status for each category
total_spent = 0
over_count = 0
savings_goal_met = False
biggest_over = ""
biggest_over_amount = 0

print("\n----- MONTHLY MONEY REPORT -----")
print("Name:", name)
print("Pocket Money: Rs.", pocket_money)
print()

for category in plan:
    budget = budgets[category]
    actual = actuals[category]

    if category == SAVINGS:
        if actual >= budget:
            status = "Goal met!"
            savings_goal_met = True
        else:
            status = "Saved Rs. " + str(budget - actual) + " less"
    else:
        total_spent = total_spent + actual

        if actual > budget:
            status = "OVER by Rs. " + str(actual - budget)
            over_count = over_count + 1

            if actual - budget > biggest_over_amount:
                biggest_over_amount = actual - budget
                biggest_over = category

        elif actual == budget:
            status = "Exactly on budget"
        else:
            status = "Under by Rs. " + str(budget - actual)

    print(category, "| Budget: Rs.", budget, "| Used: Rs.", actual, "|", status)

# Totals
total_saved = actuals[SAVINGS]
money_used = total_spent + total_saved

print("\nTotal Spent: Rs.", total_spent)
print("Total Saved: Rs.", total_saved)

if money_used > pocket_money:
    print("You used Rs.", money_used - pocket_money, "more than you had!")
else:
    print("Left Over: Rs.", pocket_money - money_used, "- Add it to your savings!")

# Rating
if over_count == 0 and savings_goal_met:
    rating = "Money Smart Star!"
elif over_count <= 1:
    rating = "Good Planner!"
else:
    rating = "Make a better plan next month."

print("Rating:", rating)

if biggest_over != "":
    print("Watch out: You overspent the most on", biggest_over,
          "(Rs.", biggest_over_amount, "extra)")
