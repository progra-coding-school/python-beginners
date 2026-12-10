
# FD Savings Calculator (Simple Interest)

# Extra interest for senior citizens (constant)
SENIOR_BONUS = 0.5

name = input("Enter depositor name: ")
age = int(input("Enter depositor age: "))
principal = int(input("Enter amount to deposit: Rs."))
years = int(input("Enter number of years: "))
goal = int(input("Enter your savings goal: Rs."))

# Find the interest rate based on years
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

# Simple Interest = (Principal x Rate x Years) / 100
interest = round((principal * rate * years) / 100, 2)
maturity = round(principal + interest, 2)

# Interest per month (never divide by 0!)
if years >= 1:
    monthly_interest = round(interest / (years * 12), 2)

else:
    monthly_interest = 0

# Check the savings goal
if years < 1:
    status = "Invalid! An FD must be for at least 1 year."

elif maturity >= goal:
    status = "Goal reached! You will have Rs. " + str(round(maturity - goal, 2)) + " more than your goal."

else:
    status = "Short by Rs. " + str(round(goal - maturity, 2)) + ". Try a bigger deposit or more years."

print("\n----- FD RECEIPT -----")
print("Depositor:", name, "| Age:", age)
print("Principal: Rs.", principal)
print("Years:", years, "| Interest Rate:", rate, "% per year")
print("Interest Earned: Rs.", interest, "(about Rs.", monthly_interest, "per month)")
print("Maturity Amount: Rs.", maturity)
print("Savings Goal: Rs.", goal)
print("Status:", status)
