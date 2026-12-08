
# Number Guessing Game Using Functions

import random

# The range of numbers (constants)
MIN_NUMBER = 1
MAX_NUMBER = 100


def get_secret_number():
    secret = random.randint(MIN_NUMBER, MAX_NUMBER)
    return secret


def get_clues(secret):

    # Clue 1: even or odd
    if secret % 2 == 0:
        clue1 = "The number is EVEN."
    else:
        clue1 = "The number is ODD."

    # Clue 2: which half
    if secret <= 50:
        clue2 = "The number is between 1 and 50."
    else:
        clue2 = "The number is between 51 and 100."

    return clue1, clue2


def get_player_guess():
    name = input("\nEnter your name: ")
    guess = int(input("Enter your guess: "))
    return name, guess


def get_direction(guess, secret):

    if guess > secret:
        direction = "too high"
    elif guess < secret:
        direction = "too low"
    else:
        direction = "exactly right"

    return direction


def evaluate_guess(guess, difference):

    if guess < MIN_NUMBER or guess > MAX_NUMBER:
        result = "Invalid guess! Choose 1 to 100."
        score = 0

    elif difference == 0:
        result = "Bullseye! You guessed it!"
        score = 100

    else:
        score = 100 - difference

        if difference <= 3:
            result = "Very hot! So close!"
        elif difference <= 10:
            result = "Warm. You are close!"
        elif difference <= 25:
            result = "Cool. Not too far."
        else:
            result = "Ice cold! Far away."

    return result, score


def check_clue_used(guess, secret):

    if guess % 2 == secret % 2:
        tip = "Smart! Your guess matched the even/odd clue."
    else:
        tip = "Tip: Your guess did not match the even/odd clue!"

    return tip


def display_result(name, guess, secret, direction, difference, result, score, tip):
    print("\n----- GAME RESULT -----")
    print("Player:", name)
    print("Your Guess:", guess, "| Secret Number:", secret)
    print("Your guess was", direction, "(off by", difference, ")")
    print("Result:", result)
    print("Score:", score, "/ 100")
    print(tip)


# Main Program

secret = get_secret_number()

clue1, clue2 = get_clues(secret)

print("----- GUESS THE NUMBER -----")
print("I am thinking of a number from", MIN_NUMBER, "to", MAX_NUMBER)
print("Clue 1:", clue1)
print("Clue 2:", clue2)

name, guess = get_player_guess()

difference = abs(guess - secret)

direction = get_direction(guess, secret)

result, score = evaluate_guess(guess, difference)

tip = check_clue_used(guess, secret)

display_result(name, guess, secret, direction, difference, result, score, tip)
