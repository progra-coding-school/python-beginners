
# Cows and Bulls - Code Breaker

import random

# Game settings (constants)
CODE_LENGTH = 3
MAX_ATTEMPTS = 10

# The computer makes a secret code with all DIFFERENT digits
digits = random.sample("0123456789", CODE_LENGTH)
secret = "".join(digits)

print("----- COWS AND BULLS: CODE BREAKER -----")
print("I have locked a secret", CODE_LENGTH, "digit code. All digits are different.")
print("BULL = right digit, right place | COW = right digit, wrong place")
print("You have", MAX_ATTEMPTS, "attempts. Type Q to give up.")

name = input("\nEnter your name: ")

attempts = 0
history = []
cracked = False
gave_up = False

while attempts < MAX_ATTEMPTS:

    guess = input("\nAttempt " + str(attempts + 1) + " - Enter your guess: ").strip().upper()

    # Give up?
    if guess == "Q":
        gave_up = True
        break

    # Check the format (a wrong format does not use an attempt)
    if len(guess) != CODE_LENGTH:
        print("Please enter exactly", CODE_LENGTH, "digits.")
        continue

    if not guess.isdigit():
        print("Only digits (0-9) are allowed.")
        continue

    if len(set(guess)) != CODE_LENGTH:
        print("All digits must be different.")
        continue

    attempts = attempts + 1

    # Count bulls and cows
    bulls = 0
    cows = 0

    for i in range(CODE_LENGTH):
        if guess[i] == secret[i]:
            bulls = bulls + 1
        elif guess[i] in secret:
            cows = cows + 1

    history.append(guess + " -> " + str(bulls) + " Bull(s), " + str(cows) + " Cow(s)")

    print(bulls, "Bull(s),", cows, "Cow(s)")

    if bulls == CODE_LENGTH:
        cracked = True
        break

    print("Attempts left:", MAX_ATTEMPTS - attempts)


# Result and rank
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
