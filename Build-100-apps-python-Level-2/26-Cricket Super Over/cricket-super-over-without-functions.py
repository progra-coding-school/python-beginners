
# Cricket Super Over - Last 3 Balls Chase

import random

# Game settings (constants)
TOTAL_BALLS = 3
MIN_TARGET = 8
MAX_TARGET = 14

# The computer sets the target
target = random.randint(MIN_TARGET, MAX_TARGET)

print("----- CRICKET SUPER OVER -----")
print("Other team scored:", target - 1)
print("You need", target, "runs off", TOTAL_BALLS, "balls to WIN!")
print("Shots: 1 = Defend (safe)  2 = Drive (smart)  3 = Loft (risky)")

name = input("\nEnter the batter's name: ")

runs = 0
balls_played = 0
out = False


# ----- BALL 1 -----
print("\n--- Ball 1 ---")
shot = int(input("Choose your shot (1/2/3): "))

# The computer bowls
bowl = random.randint(1, 3)

if bowl == 1:
    bowl_name = "Yorker"
elif bowl == 2:
    bowl_name = "Good length"
else:
    bowl_name = "Short ball"

# Shot vs delivery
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
        out = True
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

runs = runs + ball_runs
balls_played = balls_played + 1

print(shot_name, "vs", bowl_name, "->", ball_runs, "run(s).", commentary)
print("Score:", runs, "/", target)


# ----- BALL 2 (only if not out and target not reached) -----
if not out and runs < target:
    print("\n--- Ball 2 ---")
    shot = int(input("Choose your shot (1/2/3): "))

    bowl = random.randint(1, 3)

    if bowl == 1:
        bowl_name = "Yorker"
    elif bowl == 2:
        bowl_name = "Good length"
    else:
        bowl_name = "Short ball"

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
            out = True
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

    runs = runs + ball_runs
    balls_played = balls_played + 1

    print(shot_name, "vs", bowl_name, "->", ball_runs, "run(s).", commentary)
    print("Score:", runs, "/", target)


# ----- BALL 3 (only if not out and target not reached) -----
if not out and runs < target:
    print("\n--- Ball 3 ---")
    shot = int(input("Choose your shot (1/2/3): "))

    bowl = random.randint(1, 3)

    if bowl == 1:
        bowl_name = "Yorker"
    elif bowl == 2:
        bowl_name = "Good length"
    else:
        bowl_name = "Short ball"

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
            out = True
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

    runs = runs + ball_runs
    balls_played = balls_played + 1

    print(shot_name, "vs", bowl_name, "->", ball_runs, "run(s).", commentary)
    print("Score:", runs, "/", target)


# Match result
if runs >= target:
    result = "YOU WON! with " + str(TOTAL_BALLS - balls_played) + " ball(s) to spare."
elif runs == target - 1:
    result = "MATCH TIED! Scores are level."
else:
    result = "You LOST by " + str(target - 1 - runs) + " run(s)."

if out:
    status = "OUT"
else:
    status = "NOT OUT"

print("\n----- SCORECARD -----")
print("Batter:", name, "(" + status + ")")
print("Target:", target)
print("Runs Scored:", runs, "off", balls_played, "ball(s)")
print("Result:", result)
