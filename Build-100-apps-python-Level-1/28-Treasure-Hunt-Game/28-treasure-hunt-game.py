import random

def draw_map(garden):
    print()
    print("    1 2 3 4 5")
    for row in range(5):
        line=str(row+1)+"   "
        for column in range(5):
            line=line+garden[row][column]+" "
        print(line)
    print()

def distance(row1,column1,row2,column2):
    return abs(row1-row2)+abs(column1-column2)

def hint(steps):
    if steps==1:
        return "VERY HOT! You are right next to it!"
    elif steps==2:
        return "Hot! Very close now."
    elif steps<=4:
        return "Warm. You are getting closer."
    else:
        return "Cold. The treasure is far away."


print("=== Treasure Hunt Game ===")
print("Paati has hidden a treasure box in the 5 x 5 garden.")
print("You have 6 tries to dig in the right spot!")
print("? = not dug yet,  x = already dug")

garden=[]
for row in range(5):
    garden.append(["?","?","?","?","?"])

treasure_row=random.randint(0,4)
treasure_column=random.randint(0,4)

tries_left=6
found=False

while tries_left>0 and found==False:
    draw_map(garden)
    print("Tries left :",tries_left)
    row=input("Dig in row (1-5) : ")
    column=input("Dig in column (1-5) : ")

    if row not in ["1","2","3","4","5"] or column not in ["1","2","3","4","5"]:
        print("Invalid! Row and column must be from 1 to 5.")
    else:
        row=int(row)-1
        column=int(column)-1

        if garden[row][column]=="x":
            print("You already dug there! Try a different spot.")
        else:
            tries_left=tries_left-1
            steps=distance(row,column,treasure_row,treasure_column)
            if steps==0:
                found=True
                garden[row][column]="T"
            else:
                garden[row][column]="x"
                print("Nothing here.",hint(steps))

garden[treasure_row][treasure_column]="T"
draw_map(garden)

if found==True:
    print("*** YOU FOUND THE TREASURE! Paati's box of sweets is yours! ***")
else:
    print("Out of tries! The treasure (T) was in row",treasure_row+1,"column",treasure_column+1)
