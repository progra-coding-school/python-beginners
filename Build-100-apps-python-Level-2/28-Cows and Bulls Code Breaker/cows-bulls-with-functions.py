
# Cows and Bulls - Code Breaker Using Functions

import random

# Game settings (constants)
CODE_LENGTH = 3
MAX_ATTEMPTS = 10


def make_secret_code():

    # All digits are DIFFERENT
    digits = random.sample("0123456789", CODE_LENGTH)
    secret = "".join(digits)
    return secret


def show_rules():
    print("----- COWS AND BULLS: CODE BREAKER -----")
    print("I have locked a secret", CODE_LENGTH, "digit code. All digits are different.")
    print("BULL = right digit, right place | COW = right digit, wrong place")
    print("You have", MAX_ATTEMPTS, "attempts. Type Q to give up.")


def check_format(guess):

    # Returns an error message, or "" if the guess is fine
    if len(guess) != CODE_LENGTH:
        return "Please enter exactly " + str(CODE_LENGTH) + " digits."

    if not guess.isdigit():
        return "Only digits (0-9) are allowed."

    if len(set(guess)) != CODE_LENGTH:
        return "All digits must be different."

    return ""


def get_guess(attempt_number):

    # Keep asking until we get Q or a guess in the correct format
    while True:
        guess = input("\nAttempt " + str(attempt_number) + " - Enter your guess: ").strip().upper()

        if guess == "Q":
            return guess

        error = check_format(guess)

        if error == "":
            return guess

        print(error)


def count_bulls_and_cows(guess, secret):

    bulls = 0
    cows = 0

    for i in range(CODE_LENGTH):
        if guess[i] == secret[i]:
            bulls = bulls + 1
        elif guess[i] in secret:
            cows = cows + 1

    return bulls, cows


def get_result_and_rank(cracked, gave_up, attempts):

    if cracked:
        result = "CODE CRACKED! The treasure box is open!"

        if attempts <= 3:
            rank = "Genius Codebreaker!"
        elif attempts <= 6:
            rank = "Sharp Detective!"
        else:
            rank = "Codebreaker!"

    elif gave_up:
        result = "You gave up!"
        rank = "-"

    else:
        result = "Out of attempts!"
        rank = "-"

    return result, rank


def display_report(name, secret, result, attempts, rank, history):
    print("\n----- GAME REPORT -----")
    print("Player:", name)
    print("Secret Code:", secret)
    print("Result:", result)
    print("Attempts Used:", attempts, "/", MAX_ATTEMPTS)
    print("Rank:", rank)

    if len(history) > 0:
        print("\nGuess History:")
        number = 1
        for entry in history:
            print("  ", number, ".", entry)
            number = number + 1


# Main Program

secret = make_secret_code()

show_rules()

name = input("\nEnter your name: ")

attempts = 0
history = []
cracked = False
gave_up = False

while attempts < MAX_ATTEMPTS:

    guess = get_guess(attempts + 1)

    if guess == "Q":
        gave_up = True
        break

    attempts = attempts + 1

    bulls, cows = count_bulls_and_cows(guess, secret)

    history.append(guess + " -> " + str(bulls) + " Bull(s), " + str(cows) + " Cow(s)")

    print(bulls, "Bull(s),", cows, "Cow(s)")

    if bulls == CODE_LENGTH:
        cracked = True
        break

    print("Attempts left:", MAX_ATTEMPTS - attempts)

result, rank = get_result_and_rank(cracked, gave_up, attempts)

display_report(name, secret, result, attempts, rank, history)
