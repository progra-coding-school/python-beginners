
# Piggy Bank Savings Goal

name = input("Enter your name: ")
item = input("What do you want to buy? ")
price = int(input("Enter the price of " + item + ": Rs."))
already_saved = int(input("Money already in your piggy bank: Rs."))
bonus = int(input("Bonus from Thatha: Rs."))
weekly_saving = int(input("How much will you save every week? Rs."))

# Calculate the total saved now
total_saved = already_saved + bonus

# Calculate the money needed, extra money and progress
if total_saved >= price:
    money_needed = 0
    extra_money = total_saved - price
    progress = 100

else:
    money_needed = price - total_saved
    extra_money = 0
    progress = round(total_saved / price * 100, 1)

# Calculate the weeks needed (round UP: even Rs.1 short needs one more week)
if money_needed == 0 or weekly_saving == 0:
    weeks = 0

else:
    weeks = money_needed // weekly_saving

    if money_needed % weekly_saving > 0:
        weeks = weeks + 1

days = weeks * 7

# Decide the status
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

print("\n----- SAVINGS GOAL REPORT -----")
print("Saver:", name)
print("Goal:", item, "- Rs.", price)
print("Total Saved: Rs.", total_saved, "(Progress:", progress, "%)")
print("Money Needed: Rs.", money_needed)
print("Extra Money: Rs.", extra_money)
print("Weekly Saving: Rs.", weekly_saving)
print("Time Needed:", weeks, "weeks (", days, "days )")
print("Status:", status)
