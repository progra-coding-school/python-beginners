
# Cricket Run Rate Calculator

team = input("Enter batting team name: ")
target = int(input("Enter target score: "))
total_overs = int(input("Enter total overs in the match: "))
runs = int(input("Enter runs scored so far: "))
overs_completed = int(input("Enter overs completed so far: "))

# Calculate the current run rate (rounded to 2 decimal places)
current_run_rate = round(runs / overs_completed, 2)

# Calculate runs needed and overs left
runs_needed = target - runs
overs_left = total_overs - overs_completed

# Decide the match status
if runs_needed <= 0:
    required_run_rate = 0
    status = "Won the Match!"

elif overs_left == 0:
    required_run_rate = 0
    status = "Lost the Match"

else:
    required_run_rate = round(runs_needed / overs_left, 2)

    if current_run_rate >= required_run_rate:
        status = "On Track"
    else:
        status = "Need to Speed Up!"

print("\n----- LIVE SCORECARD -----")
print("Team:", team)
print("Target:", target)
print("Score:", runs, "runs in", overs_completed, "overs")
print("Current Run Rate:", current_run_rate)
print("Runs Needed:", runs_needed, "in", overs_left, "overs")
print("Required Run Rate:", required_run_rate)
print("Status:", status)
