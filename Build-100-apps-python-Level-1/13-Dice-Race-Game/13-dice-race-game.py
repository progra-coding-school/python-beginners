import random

print("=== Dice Race Game ===")
print("First player to reach square 30 wins!")
print("Roll a 6 and you get a bonus jump of 2 extra squares!")
print()

player1=input("Enter the name of player 1 : ")
player2=input("Enter the name of player 2 : ")

position1=0
position2=0
winner=""

while winner=="":
    print()
    input(player1+", press Enter to roll the dice...")
    dice=random.randint(1,6)
    print(player1,"rolled a",dice)
    position1=position1+dice
    if dice==6:
        print("Bonus jump! +2 squares")
        position1=position1+2
    print(player1,"is on square",position1)

    if position1>=30:
        winner=player1
    else:
        print()
        input(player2+", press Enter to roll the dice...")
        dice=random.randint(1,6)
        print(player2,"rolled a",dice)
        position2=position2+dice
        if dice==6:
            print("Bonus jump! +2 squares")
            position2=position2+2
        print(player2,"is on square",position2)

        if position2>=30:
            winner=player2

    print("Score board ->",player1,":",position1,"|",player2,":",position2)

print()
print("*** GAME OVER ***")
print(winner,"reached square 30 first and WINS the Dice Race!")
