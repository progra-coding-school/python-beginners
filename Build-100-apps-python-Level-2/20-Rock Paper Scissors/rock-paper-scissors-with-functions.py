
# Rock Paper Scissors Using Functions

import random


def display_menu():
    print("----- ROCK PAPER SCISSORS -----")
    print("1. Rock")
    print("2. Paper")
    print("3. Scissors")


def get_player_details():
    name = input("\nEnter your name: ")
    player = int(input("Enter your choice (1-3): "))
    return name, player


def get_computer_choice():
    # The computer picks a random number: 1, 2 or 3
    computer = random.randint(1, 3)
    return computer


def get_choice_name(choice):

    if choice == 1:
        choice_name = "Rock"
    elif choice == 2:
        choice_name = "Paper"
    elif choice == 3:
        choice_name = "Scissors"
    else:
        choice_name = "Invalid"

    return choice_name


def find_winner(player, computer, name):

    if player < 1 or player > 3:
        result = "Invalid choice. Please choose 1, 2 or 3."

    elif player == computer:
        result = "It's a Draw!"

    elif (player == 1 and computer == 3) or (player == 2 and computer == 1) or (player == 3 and computer == 2):
        result = name + " wins!"

    else:
        result = "Computer wins!"

    return result


def get_reason(player, computer):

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

    return reason


def display_result(name, player_name, computer_name, result, reason):
    print("\n----- GAME RESULT -----")
    print(name, "chose:", player_name)
    print("Computer chose:", computer_name)
    print("Result:", result)
    print("Reason:", reason)


# Main Program

display_menu()

name, player = get_player_details()

computer = get_computer_choice()

player_name = get_choice_name(player)
computer_name = get_choice_name(computer)

result = find_winner(player, computer, name)

reason = get_reason(player, computer)

display_result(name, player_name, computer_name, result, reason)
