import random

def get_choice(question):
    while True:
        choice=input(question)
        if choice in ["1","2","3","4","5","6"]:
            return int(choice)
        print("Show only 1, 2, 3, 4, 5 or 6 fingers!")


print("=== Hand Cricket ===")
print("Pick a number from 1 to 6 on each ball.")
print("Batting: you score the number you pick. If the computer picks the SAME number, you are OUT!")
print()

name=input("Enter your name : ")

print()
print("--- Innings 1:",name,"is batting ---")
player_score=0
balls=0

while True:
    player=get_choice("Your shot (1-6) : ")
    computer=random.randint(1,6)
    balls=balls+1
    print("You:",player,"| Computer:",computer)

    if player==computer:
        print("OUT! Same number!")
        break

    player_score=player_score+player
    print("Score :",player_score)

target=player_score+1
print()
print(name,"scored",player_score,"runs in",balls,"balls.")
print("The computer needs",target,"runs to win.")

print()
print("--- Innings 2: The computer is batting ---")
computer_score=0

while True:
    player=get_choice("Your bowl (1-6) : ")
    computer=random.randint(1,6)
    print("You:",player,"| Computer:",computer)

    if player==computer:
        print("OUT! You got the computer out!")
        break

    computer_score=computer_score+computer
    print("Computer's score :",computer_score,"| Needs",max(target-computer_score,0),"more")

    if computer_score>=target:
        break

print()
print("--- Result ---")
print(name,":",player_score,"| Computer :",computer_score)

if computer_score>=target:
    print("The computer chased the target and WINS!")
elif computer_score==player_score:
    print("It's a TIE! What a match!")
else:
    print(name,"WINS by",player_score-computer_score,"runs!")
