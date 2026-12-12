print("=== Favourite Fruit Survey ===")
print("Each student types their favourite fruit.")
print("Type 'done' when everyone has answered.")
print()

counts={}
total=0

fruit=input("Favourite fruit : ")
fruit=fruit.strip().lower()

while fruit!="done":
    if fruit=="":
        print("Please type a fruit name.")
    else:
        counts[fruit]=counts.get(fruit,0)+1
        total=total+1
    fruit=input("Favourite fruit : ")
    fruit=fruit.strip().lower()

print()
if total==0:
    print("No one answered the survey!")
else:
    print("--- Survey Results (",total,"students ) ---")
    for fruit in sorted(counts):
        print(fruit.title().ljust(12),"| "+"* "*counts[fruit]+str(counts[fruit]))

    highest=max(counts.values())
    winners=[]
    for fruit in counts:
        if counts[fruit]==highest:
            winners.append(fruit.title())

    print()
    print("Different fruits named :",len(counts))
    if len(winners)==1:
        print("The class favourite is",winners[0],"with",highest,"votes!")
    else:
        print("It's a tie between",", ".join(winners),"with",highest,"votes each!")
