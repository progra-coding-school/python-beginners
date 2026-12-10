
# Cricket Super Over - Last 3 Balls Chase Using Functions

import random

# Game settings (constants)
TOTAL_BALLS = 3
MIN_TARGET = 8
MAX_TARGET = 14


def get_target():
    target = random.randint(MIN_TARGET, MAX_TARGET)
    return target


def get_shot(ball_number):
    print("\n--- Ball", ball_number, "---")
    shot = int(input("Choose your shot (1/2/3): "))
    return shot


def get_delivery():

    # The computer bowls
    bowl = random.randint(1, 3)

    if bowl == 1:
        bowl_name = "Yorker"
    elif bowl == 2:
        bowl_name = "Good length"
    else:
        bowl_name = "Short ball"

    return bowl, bowl_name


def play_shot(shot, bowl):

    is_out = False

    if shot == 1:
        shot_name = "Defend"
        if bowl == 1:
            ball_runs = 0
            commentary = "Solid block. Dot ball."
        else:
            ball_runs = 1
            commentary = "Tapped away for a quick single."

    elif shot == 2:
        shot_name = "Drive"
        if bowl == 1:
            ball_runs = 0
            commentary = "Dug out! No run."
        elif bowl == 2:
            ball_runs = 4
            commentary = "FOUR! Cracking cover drive!"
        else:
            ball_runs = 2
            commentary = "Pushed into the gap. Two runs."

    elif shot == 3:
        shot_name = "Loft"
        if bowl == 1:
            ball_runs = 0
            is_out = True
            commentary = "BOWLED! The yorker hits the stumps!"
        elif bowl == 2:
            ball_runs = 2
            commentary = "Mis-hit! Lands safe. Two runs."
        else:
            ball_runs = 6
            commentary = "SIX! Out of the ground!"

    else:
        shot_name = "Wrong choice"
        ball_runs = 0
        commentary = "Swing and a miss!"

    return shot_name, ball_runs, is_out, commentary


def play_ball(ball_number):

    # One ball = choose a shot, the computer bowls, see what happens
    shot = get_shot(ball_number)
    bowl, bowl_name = get_delivery()
    shot_name, ball_runs, is_out, commentary = play_shot(shot, bowl)

    print(shot_name, "vs", bowl_name, "->", ball_runs, "run(s).", commentary)

    return ball_runs, is_out


def is_chase_on(runs, target, out):

    # Keep batting only if NOT out AND the target is NOT reached yet
    if not out and runs < target:
        return True
    else:
        return False


def get_match_result(runs, target, balls_played):

    if runs >= target:
        result = "YOU WON! with " + str(TOTAL_BALLS - balls_played) + " ball(s) to spare."
    elif runs == target - 1:
        result = "MATCH TIED! Scores are level."
    else:
        result = "You LOST by " + str(target - 1 - runs) + " run(s)."

    return result


def display_scorecard(name, target, runs, balls_played, out, result):

    if out:
        status = "OUT"
    else:
        status = "NOT OUT"

    print("\n----- SCORECARD -----")
    print("Batter:", name, "(" + status + ")")
    print("Target:", target)
    print("Runs Scored:", runs, "off", balls_played, "ball(s)")
    print("Result:", result)


# Main Program

target = get_target()

print("----- CRICKET SUPER OVER -----")
print("Other team scored:", target - 1)
print("You need", target, "runs off", TOTAL_BALLS, "balls to WIN!")
print("Shots: 1 = Defend (safe)  2 = Drive (smart)  3 = Loft (risky)")

name = input("\nEnter the batter's name: ")

runs = 0
balls_played = 0
out = False

# Ball 1
ball_runs, out = play_ball(1)
runs = runs + ball_runs
balls_played = balls_played + 1
print("Score:", runs, "/", target)

# Ball 2
if is_chase_on(runs, target, out):
    ball_runs, out = play_ball(2)
    runs = runs + ball_runs
    balls_played = balls_played + 1
    print("Score:", runs, "/", target)

# Ball 3
if is_chase_on(runs, target, out):
    ball_runs, out = play_ball(3)
    runs = runs + ball_runs
    balls_played = balls_played + 1
    print("Score:", runs, "/", target)

result = get_match_result(runs, target, balls_played)

display_scorecard(name, target, runs, balls_played, out, result)
