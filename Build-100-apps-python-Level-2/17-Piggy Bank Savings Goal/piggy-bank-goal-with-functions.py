
# Piggy Bank Savings Goal Using Functions

def get_savings_details():
    name = input("Enter your name: ")
    item = input("What do you want to buy? ")
    price = int(input("Enter the price of " + item + ": Rs."))
    already_saved = int(input("Money already in your piggy bank: Rs."))
    bonus = int(input("Bonus from Thatha: Rs."))
    weekly_saving = int(input("How much will you save every week? Rs."))
    return name, item, price, already_saved, bonus, weekly_saving


def calculate_money_needed(price, total_saved):

    if total_saved >= price:
        money_needed = 0
        extra_money = total_saved - price

    else:
        money_needed = price - total_saved
        extra_money = 0

    return money_needed, extra_money


def calculate_progress(total_saved, price):

    if total_saved >= price:
        progress = 100

    else:
        progress = round(total_saved / price * 100, 1)

    return progress


def calculate_weeks_needed(money_needed, weekly_saving):

    # Never divide by 0!
    if money_needed == 0 or weekly_saving == 0:
        weeks = 0

    else:
        weeks = money_needed // weekly_saving

        # Round UP: even Rs.1 short needs one more week
        if money_needed % weekly_saving > 0:
            weeks = weeks + 1

    return weeks


def get_status(money_needed, weekly_saving, weeks):

    if money_needed == 0:
        status = "Hurray! You can buy it now!"

    elif weekly_saving == 0:
        status = "You must save something every week to reach your goal!"

    elif weeks <= 4:
        status = "Almost there! Just " + str(weeks) + " weeks to go."

    elif weeks <= 12:
        status = "Keep saving! You will get it in " + str(weeks) + " weeks."

    else:
        status = "Long way to go. Try to save a little more each week!"

    return status


def display_report(name, item, price, total_saved, progress, money_needed,
                   extra_money, weekly_saving, weeks, days, status):
    print("\n----- SAVINGS GOAL REPORT -----")
    print("Saver:", name)
    print("Goal:", item, "- Rs.", price)
    print("Total Saved: Rs.", total_saved, "(Progress:", progress, "%)")
    print("Money Needed: Rs.", money_needed)
    print("Extra Money: Rs.", extra_money)
    print("Weekly Saving: Rs.", weekly_saving)
    print("Time Needed:", weeks, "weeks (", days, "days )")
    print("Status:", status)


# Main Program

name, item, price, already_saved, bonus, weekly_saving = get_savings_details()

total_saved = already_saved + bonus

money_needed, extra_money = calculate_money_needed(price, total_saved)

progress = calculate_progress(total_saved, price)

weeks = calculate_weeks_needed(money_needed, weekly_saving)

days = weeks * 7

status = get_status(money_needed, weekly_saving, weeks)

display_report(name, item, price, total_saved, progress, money_needed,
               extra_money, weekly_saving, weeks, days, status)
