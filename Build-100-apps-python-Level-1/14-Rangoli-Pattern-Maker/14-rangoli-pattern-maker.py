print("=== Rangoli Pattern Maker ===")

size=input("Enter the size of the rangoli (1 to 10) : ")
size=int(size)
symbol=input("Enter the symbol to draw with (like * or o) : ")

if size<1 or size>10:
    print("Invalid size! Please enter a number from 1 to 10.")
else:
    print()
    print("--- Pattern 1: Triangle (using a loop inside a loop) ---")
    for row in range(1,size+1):
        line=""
        for column in range(1,row+1):
            line=line+symbol+" "
        print(line)

    print()
    print("--- Pattern 2: Pyramid ---")
    for row in range(1,size+1):
        print(" "*(size-row)+(symbol+" ")*row)

    print()
    print("--- Pattern 3: Diamond Rangoli ---")
    for row in range(1,size+1):
        print(" "*(size-row)+(symbol+" ")*row)
    for row in range(size-1,0,-1):
        print(" "*(size-row)+(symbol+" ")*row)

    print()
    print("Happy Pongal! Your rangoli is ready!")
