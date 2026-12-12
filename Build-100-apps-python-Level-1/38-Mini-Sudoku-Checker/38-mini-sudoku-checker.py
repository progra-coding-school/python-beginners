def get_row(row_number):
    while True:
        text=input("Row "+str(row_number)+" : ")
        parts=text.split()
        valid=True
        if len(parts)!=4:
            valid=False
        for part in parts:
            if part not in ["1","2","3","4"]:
                valid=False
        if valid==True:
            row=[]
            for part in parts:
                row.append(int(part))
            return row
        print("Please type exactly 4 numbers from 1 to 4, with spaces. Example: 1 2 3 4")

def show_grid(grid):
    print()
    for r in range(4):
        print(" ",grid[r][0],grid[r][1],"|",grid[r][2],grid[r][3])
        if r==1:
            print("  ----+----")
    print()


print("=== Mini Sudoku Checker (4 x 4) ===")
print("Rules: every ROW, every COLUMN and every 2 x 2 BOX must have 1, 2, 3 and 4.")
print("Type each row as 4 numbers with spaces, like: 1 2 3 4")
print()

grid=[]
for r in range(1,5):
    grid.append(get_row(r))

show_grid(grid)

problems=[]

for r in range(4):
    if len(set(grid[r]))!=4:
        problems.append("Row "+str(r+1)+" has a repeated number.")

for c in range(4):
    column=[]
    for r in range(4):
        column.append(grid[r][c])
    if len(set(column))!=4:
        problems.append("Column "+str(c+1)+" has a repeated number.")

box_names=["Top-left","Top-right","Bottom-left","Bottom-right"]
box_number=0
for start_row in [0,2]:
    for start_column in [0,2]:
        box=[]
        for r in range(start_row,start_row+2):
            for c in range(start_column,start_column+2):
                box.append(grid[r][c])
        if len(set(box))!=4:
            problems.append(box_names[box_number]+" box has a repeated number.")
        box_number=box_number+1

if len(problems)==0:
    print("SOLVED! Every row, column and box is correct. Well done!")
else:
    print("Not solved yet. Problems found :",len(problems))
    for problem in problems:
        print(" -",problem)
