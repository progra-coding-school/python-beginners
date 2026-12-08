
# Rock Paper Scissors

import random

# Show the menu
print("----- ROCK PAPER SCISSORS -----")
print("1. Rock")
print("2. Paper")
print("3. Scissors")

name = input("\nEnter your name: ")
player = int(input("Enter your choice (1-3): "))

# The computer picks a random number: 1, 2 or 3
computer = random.randint(1, 3)

# Change the player's number into a name
if player == 1:
    player_name = "Rock"
elif player == 2:
    player_name = "Paper"
elif player == 3:
    player_name = "Scissors"
else:
    player_name = "Invalid"

# Change the computer's number into a name
if computer == 1:
    computer_name = "Rock"
elif computer == 2:
    computer_name = "Paper"
else:
    computer_name = "Scissors"

# Find the result
if player < 1 or player > 3:
    result = "Invalid choice. Please choose 1, 2 or 3."

elif player == computer:
    result = "It's a Draw!"

elif (player == 1 and computer == 3) or (player == 2 and computer == 1) or (player == 3 and computer == 2):
    result = name + " wins!"

else:
    result = "Computer wins!"

# Find the reason
if player < 1 or player > 3:
    reason = "-"

elif player == computer:
    reason = "Both chose the same"

elif (player == 1 and computer == 3) or (player == 3 and computer == 1):
    reason = "Rock crushes Scissors"

elif (player == 2 and computer == 1) or (player == 1 and computer == 2):
    reason = "Paper covers Rock"

else:
    reason = "Scissors cut Paper"

print("\n----- GAME RESULT -----")
print(name, "chose:", player_name)
print("Computer chose:", computer_name)
print("Result:", result)
print("Reason:", reason)
