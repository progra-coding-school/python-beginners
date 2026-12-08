
# Number Guessing Game

import random

# The range of numbers (constants)
MIN_NUMBER = 1
MAX_NUMBER = 100

# The computer picks a secret number
secret = random.randint(MIN_NUMBER, MAX_NUMBER)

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

print("----- GUESS THE NUMBER -----")
print("I am thinking of a number from", MIN_NUMBER, "to", MAX_NUMBER)
print("Clue 1:", clue1)
print("Clue 2:", clue2)

name = input("\nEnter your name: ")
guess = int(input("Enter your guess: "))

# How far is the guess from the secret number?
difference = abs(guess - secret)

# Direction
if guess > secret:
    direction = "too high"
elif guess < secret:
    direction = "too low"
else:
    direction = "exactly right"

# Result and score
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

# Did the player use the even/odd clue?
if guess % 2 == secret % 2:
    tip = "Smart! Your guess matched the even/odd clue."
else:
    tip = "Tip: Your guess did not match the even/odd clue!"

print("\n----- GAME RESULT -----")
print("Player:", name)
print("Your Guess:", guess, "| Secret Number:", secret)
print("Your guess was", direction, "(off by", difference, ")")
print("Result:", result)
print("Score:", score, "/ 100")
print(tip)
