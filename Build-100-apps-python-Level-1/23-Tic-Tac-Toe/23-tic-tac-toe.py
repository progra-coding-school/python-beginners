print("=== Tic-Tac-Toe ===")

player_x=input("Enter the name of player X : ")
player_o=input("Enter the name of player O : ")

board=[[" "," "," "],
       [" "," "," "],
       [" "," "," "]]

current_symbol="X"
current_name=player_x
moves=0
winner=""

while winner=="" and moves<9:
    print()
    print("    1   2   3")
    for row in range(3):
        print(row+1,"  "+board[row][0]+" | "+board[row][1]+" | "+board[row][2])
        if row<2:
            print("   ---+---+---")
    print()

    print(current_name+"'s turn ("+current_symbol+")")
    row=input("Enter the row (1-3) : ")
    column=input("Enter the column (1-3) : ")

    if row not in ["1","2","3"] or column not in ["1","2","3"]:
        print("Invalid! Row and column must be 1, 2 or 3. Try again.")
    else:
        row=int(row)-1
        column=int(column)-1

        if board[row][column]!=" ":
            print("That box is already taken! Try again.")
        else:
            board[row][column]=current_symbol
            moves=moves+1

            for r in range(3):
                if board[r][0]==current_symbol and board[r][1]==current_symbol and board[r][2]==current_symbol:
                    winner=current_name
            for c in range(3):
                if board[0][c]==current_symbol and board[1][c]==current_symbol and board[2][c]==current_symbol:
                    winner=current_name
            if board[0][0]==current_symbol and board[1][1]==current_symbol and board[2][2]==current_symbol:
                winner=current_name
            if board[0][2]==current_symbol and board[1][1]==current_symbol and board[2][0]==current_symbol:
                winner=current_name

            if current_symbol=="X":
                current_symbol="O"
                current_name=player_o
            else:
                current_symbol="X"
                current_name=player_x

print()
print("    1   2   3")
for row in range(3):
    print(row+1,"  "+board[row][0]+" | "+board[row][1]+" | "+board[row][2])
    if row<2:
        print("   ---+---+---")
print()

if winner!="":
    print("*** "+winner+" WINS! ***")
else:
    print("*** It's a DRAW! Well played, both of you! ***")
