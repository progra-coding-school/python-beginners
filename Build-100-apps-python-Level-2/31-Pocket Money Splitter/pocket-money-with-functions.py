
# Pocket Money Splitter Using Functions

SAVINGS = "Savings"


def get_plan():

    # Category -> percentage of pocket money
    plan = {
        "Savings": 30,
        "Snacks": 20,
        "Books & Stationery": 20,
        "Fun & Games": 20,
        "Gifts & Sharing": 10
    }
    return plan


def is_plan_valid(plan):

    total_percent = 0
    for category in plan:
        total_percent = total_percent + plan[category]

    if total_percent != 100:
        print("The plan adds up to", total_percent, "% - it must be 100%!")
        return False
    return True


def get_amount(question, allow_zero):

    # Keep asking until we get a proper number
    while True:
        try:
            amount = float(input(question))

            if amount > 0 or (allow_zero and amount == 0):
                return amount

            if allow_zero:
                print("Amount cannot be negative.")
            else:
                print("Pocket money must be more than 0.")

        except ValueError:
            print("Please enter a number.")


def calculate_budgets(plan, pocket_money):

    budgets = {}
    print("\nYour plan for this month:")
    for category in plan:
        budgets[category] = pocket_money * plan[category] / 100
        print("  ", category, "(", plan[category], "% ) : Rs.", budgets[category])
    return budgets


def get_actuals(plan):

    actuals = {}
    print("\nEnd of the month! Enter what you actually used.")
    for category in plan:
        if category == SAVINGS:
            question = "  How much did you SAVE? Rs."
        else:
            question = "  How much did you spend on " + category + "? Rs."

        actuals[category] = get_amount(question, True)
    return actuals


def get_status(category, budget, actual):

    # Returns the status text and how much was overspent (0 if none)
    if category == SAVINGS:
        if actual >= budget:
            return "Goal met!", 0
        return "Saved Rs. " + str(budget - actual) + " less", 0

    if actual > budget:
        return "OVER by Rs. " + str(actual - budget), actual - budget
    elif actual == budget:
        return "Exactly on budget", 0
    else:
        return "Under by Rs. " + str(budget - actual), 0


def get_rating(over_count, savings_goal_met):
    if over_count == 0 and savings_goal_met:
        return "Money Smart Star!"
    elif over_count <= 1:
        return "Good Planner!"
    else:
        return "Make a better plan next month."


def display_report(name, pocket_money, plan, budgets, actuals):

    total_spent = 0
    over_count = 0
    biggest_over = ""
    biggest_over_amount = 0

    print("\n----- MONTHLY MONEY REPORT -----")
    print("Name:", name)
    print("Pocket Money: Rs.", pocket_money)
    print()

    for category in plan:
        budget = budgets[category]
        actual = actuals[category]

        status, over_amount = get_status(category, budget, actual)

        if category != SAVINGS:
            total_spent = total_spent + actual

        if over_amount > 0:
            over_count = over_count + 1
            if over_amount > biggest_over_amount:
                biggest_over_amount = over_amount
                biggest_over = category

        print(category, "| Budget: Rs.", budget, "| Used: Rs.", actual, "|", status)

    total_saved = actuals[SAVINGS]
    money_used = total_spent + total_saved
    savings_goal_met = total_saved >= budgets[SAVINGS]

    print("\nTotal Spent: Rs.", total_spent)
    print("Total Saved: Rs.", total_saved)

    if money_used > pocket_money:
        print("You used Rs.", money_used - pocket_money, "more than you had!")
    else:
        print("Left Over: Rs.", pocket_money - money_used, "- Add it to your savings!")

    print("Rating:", get_rating(over_count, savings_goal_met))

    if biggest_over != "":
        print("Watch out: You overspent the most on", biggest_over,
              "(Rs.", biggest_over_amount, "extra)")


# Main Program

plan = get_plan()

if not is_plan_valid(plan):
    exit()

print("----- POCKET MONEY SPLITTER -----")
name = input("Enter your name: ")

pocket_money = get_amount("Enter your monthly pocket money: Rs.", False)

budgets = calculate_budgets(plan, pocket_money)

actuals = get_actuals(plan)

display_report(name, pocket_money, plan, budgets, actuals)
