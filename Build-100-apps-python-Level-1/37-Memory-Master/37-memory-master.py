import random
import time

def clear_screen():
    print("\n"*60)


print("=== Memory Master ===")
print("Watch the numbers carefully. They will disappear!")
print("Then type them back in the same order, without spaces.")

name=input("Enter your name : ")
length=3
best=0

while True:
    print()
    input("Round with "+str(length)+" numbers. Press Enter when you are ready...")

    sequence=""
    for count in range(length):
        sequence=sequence+str(random.randint(0,9))

    print()
    print("REMEMBER:   "+"  ".join(sequence))
    time.sleep(length)
    clear_screen()

    answer=input("Type the numbers you saw : ")
    answer=answer.replace(" ","")

    if answer==sequence:
        best=length
        print("Perfect! You remembered",length,"numbers!")
        if length==10:
            print("You reached 10 numbers. That's a MEMORY MASTER!")
            break
        length=length+1
    else:
        print("Oops! The numbers were",sequence)
        break

print()
print("--- Game Over ---")
print(name+", your best memory is",best,"numbers.")
if best>=8:
    print("Badge: MEMORY MASTER!")
elif best>=5:
    print("Badge: SHARP MIND! (Most adults remember about 7.)")
else:
    print("Badge: KEEP TRAINING! Your memory gets stronger with practice.")
