print("=== One Over Cricket Scorer ===")

batsman=input("Enter the batsman's name : ")
bowler=input("Enter the bowler's name : ")

total_runs=0
fours=0
sixes=0
dot_balls=0

print()
print("Enter the runs scored on each ball (0 to 6).")

for ball in range(1,7):
    runs=input("Ball "+str(ball)+" : ")
    runs=int(runs)

    if runs<0 or runs>6:
        print("Invalid runs! Counting this ball as 0.")
        runs=0

    total_runs=total_runs+runs

    if runs==0:
        dot_balls=dot_balls+1
        print("Dot ball! Good bowling by",bowler)
    elif runs==4:
        fours=fours+1
        print("FOUR! What a shot by",batsman)
    elif runs==6:
        sixes=sixes+1
        print("SIX! The ball is out of the ground!")
    else:
        print(runs,"runs taken.")

    print("Score after ball",ball,":",total_runs)

print()
print("--- Over Summary ---")
print("Batsman    :",batsman)
print("Bowler     :",bowler)
print("Total runs :",total_runs)
print("Fours      :",fours)
print("Sixes      :",sixes)
print("Dot balls  :",dot_balls)
print("Runs from boundaries :",fours*4+sixes*6)

if total_runs==0:
    print("MAIDEN OVER! Brilliant bowling by",bowler+"!")
elif total_runs>=15:
    print("BIG OVER!",batsman,"is on fire!")
else:
    print("A good, steady over.")
