
# Cricket Run Rate Calculator Using Functions

def get_match_details():
    team = input("Enter batting team name: ")
    target = int(input("Enter target score: "))
    total_overs = int(input("Enter total overs in the match: "))
    runs = int(input("Enter runs scored so far: "))
    overs_completed = int(input("Enter overs completed so far: "))
    return team, target, total_overs, runs, overs_completed


def calculate_current_run_rate(runs, overs_completed):
    current_run_rate = round(runs / overs_completed, 2)
    return current_run_rate


def calculate_runs_and_overs_left(target, runs, total_overs, overs_completed):
    runs_needed = target - runs
    overs_left = total_overs - overs_completed
    return runs_needed, overs_left


def get_match_status(runs_needed, overs_left, current_run_rate):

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

    return required_run_rate, status


def display_scorecard(team, target, runs, overs_completed, current_run_rate,
                      runs_needed, overs_left, required_run_rate, status):
    print("\n----- LIVE SCORECARD -----")
    print("Team:", team)
    print("Target:", target)
    print("Score:", runs, "runs in", overs_completed, "overs")
    print("Current Run Rate:", current_run_rate)
    print("Runs Needed:", runs_needed, "in", overs_left, "overs")
    print("Required Run Rate:", required_run_rate)
    print("Status:", status)


# Main Program

team, target, total_overs, runs, overs_completed = get_match_details()

current_run_rate = calculate_current_run_rate(runs, overs_completed)

runs_needed, overs_left = calculate_runs_and_overs_left(
    target, runs, total_overs, overs_completed)

required_run_rate, status = get_match_status(
    runs_needed, overs_left, current_run_rate)

display_scorecard(team, target, runs, overs_completed, current_run_rate,
                  runs_needed, overs_left, required_run_rate, status)
