
# FD Savings Calculator Using Functions (Simple Interest)

# Extra interest for senior citizens (constant)
SENIOR_BONUS = 0.5


def get_fd_details():
    name = input("Enter depositor name: ")
    age = int(input("Enter depositor age: "))
    principal = int(input("Enter amount to deposit: Rs."))
    years = int(input("Enter number of years: "))
    goal = int(input("Enter your savings goal: Rs."))
    return name, age, principal, years, goal


def get_interest_rate(years, age):

    if years < 1:
        rate = 0

    elif years >= 5:
        rate = 7.5

    elif years >= 3:
        rate = 7.0

    else:
        rate = 6.5

    # Senior citizens get extra interest
    if years >= 1 and age >= 60:
        rate = rate + SENIOR_BONUS

    return rate


def calculate_interest(principal, rate, years):
    # Simple Interest = (Principal x Rate x Years) / 100
    interest = round((principal * rate * years) / 100, 2)
    return interest


def calculate_monthly_interest(interest, years):

    # Never divide by 0!
    if years >= 1:
        monthly_interest = round(interest / (years * 12), 2)

    else:
        monthly_interest = 0

    return monthly_interest


def check_goal(years, maturity, goal):

    if years < 1:
        status = "Invalid! An FD must be for at least 1 year."

    elif maturity >= goal:
        status = "Goal reached! You will have Rs. " + str(round(maturity - goal, 2)) + " more than your goal."

    else:
        status = "Short by Rs. " + str(round(goal - maturity, 2)) + ". Try a bigger deposit or more years."

    return status


def display_receipt(name, age, principal, years, rate,
                    interest, monthly_interest, maturity, goal, status):
    print("\n----- FD RECEIPT -----")
    print("Depositor:", name, "| Age:", age)
    print("Principal: Rs.", principal)
    print("Years:", years, "| Interest Rate:", rate, "% per year")
    print("Interest Earned: Rs.", interest, "(about Rs.", monthly_interest, "per month)")
    print("Maturity Amount: Rs.", maturity)
    print("Savings Goal: Rs.", goal)
    print("Status:", status)


# Main Program

name, age, principal, years, goal = get_fd_details()

rate = get_interest_rate(years, age)

interest = calculate_interest(principal, rate, years)

maturity = round(principal + interest, 2)

monthly_interest = calculate_monthly_interest(interest, years)

status = check_goal(years, maturity, goal)

display_receipt(name, age, principal, years, rate,
                interest, monthly_interest, maturity, goal, status)
