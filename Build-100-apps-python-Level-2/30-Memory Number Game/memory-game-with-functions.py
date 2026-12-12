
# Memory Number Game Using Functions

import random
import time

# Game settings (constants)
START_DIGITS = 3
MAX_DIGITS = 10
MAX_LIVES = 2
SHOW_SECONDS = 3
POINTS_PER_DIGIT = 10


def show_rules():
    print("----- MEMORY NUMBER GAME -----")
    print("Remember the number. It will disappear in", SHOW_SECONDS, "seconds!")
    print("Every correct answer adds one more digit. You have", MAX_LIVES, "lives.")


def make_number(digits):

    # One digit at a time (as a string)
    number = ""
    for i in range(digits):
        number = number + str(random.randint(0, 9))
    return number


def show_and_hide(level, number):
    print("\nLevel", level, "-", len(number), "digits")
    print("Remember:", " ".join(number))

    time.sleep(SHOW_SECONDS)

    # Hide the number by pushing it off the screen
    print("\n" * 40)


def count_matches(number, answer):

    # How many digits were in the correct place?
    matched = 0
    for i in range(len(number)):
        if i < len(answer) and answer[i] == number[i]:
            matched = matched + 1
    return matched


def get_rank(best):
    if best >= 8:
        return "Memory Master!"
    elif best >= 6:
        return "Super Memory!"
    elif best >= 4:
        return "Good Memory!"
    else:
        return "Keep Practising!"


def display_report(name, result, score, best, rank, history):
    print("\n----- GAME REPORT -----")
    print("Player:", name)
    print("Result:", result)
    print("Score:", score)
    print("Longest Number Remembered:", best, "digits")
    print("Rank:", rank)

    print("\nRound History:")
    for entry in history:
        print("  -", entry)


# Main Program

show_rules()

name = input("\nEnter your name: ")
input("Press Enter when you are ready...")

digits = START_DIGITS
lives = MAX_LIVES
score = 0
best = 0
history = []
level = 1

while lives > 0 and digits <= MAX_DIGITS:

    number = make_number(digits)

    show_and_hide(level, number)

    answer = input("Type the number: ").replace(" ", "")

    if answer == number:
        score = score + digits * POINTS_PER_DIGIT
        best = digits
        print("Correct! +", digits * POINTS_PER_DIGIT)
        history.append("Level " + str(level) + ": " + number + " - typed " + answer + " - Correct")
        digits = digits + 1
    else:
        lives = lives - 1
        matched = count_matches(number, answer)
        print("Oops! The number was", number)
        print(matched, "out of", digits, "digits were in the correct place.")
        print("Lives left:", lives)
        history.append("Level " + str(level) + ": " + number + " - typed " + answer + " - Wrong")

    level = level + 1

if digits > MAX_DIGITS:
    result = "You beat every level!"
else:
    result = "Out of lives!"

rank = get_rank(best)

display_report(name, result, score, best, rank, history)
