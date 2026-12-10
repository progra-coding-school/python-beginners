print("=== Class Monitor Election ===")
print("Candidates:")
print("1. Aarav")
print("2. Diya")
print("3. Kabir")
print("Enter 0 when all the students have voted.")
print()

votes_aarav=0
votes_diya=0
votes_kabir=0
invalid_votes=0

vote=input("Enter your vote (1, 2 or 3) : ")

while vote!="0":
    if vote=="1":
        votes_aarav=votes_aarav+1
        print("Thank you! Your vote is recorded.")
    elif vote=="2":
        votes_diya=votes_diya+1
        print("Thank you! Your vote is recorded.")
    elif vote=="3":
        votes_kabir=votes_kabir+1
        print("Thank you! Your vote is recorded.")
    else:
        invalid_votes=invalid_votes+1
        print("Invalid vote! This vote will not be counted.")
    vote=input("Enter your vote (1, 2 or 3) : ")

total_votes=votes_aarav+votes_diya+votes_kabir

print()
print("--- Election Results ---")
print("Aarav :",votes_aarav,"votes")
print("Diya  :",votes_diya,"votes")
print("Kabir :",votes_kabir,"votes")
print("Total valid votes :",total_votes)
print("Invalid votes     :",invalid_votes)
print()

if total_votes==0:
    print("No one voted! The election must be held again.")
elif votes_aarav>votes_diya and votes_aarav>votes_kabir:
    print("Aarav is the new Class Monitor!")
elif votes_diya>votes_aarav and votes_diya>votes_kabir:
    print("Diya is the new Class Monitor!")
elif votes_kabir>votes_aarav and votes_kabir>votes_diya:
    print("Kabir is the new Class Monitor!")
elif votes_aarav==votes_diya and votes_diya==votes_kabir:
    print("It's a three-way tie! Meena ma'am will hold a re-election.")
elif votes_aarav==votes_diya:
    print("It's a tie between Aarav and Diya! Meena ma'am will decide.")
elif votes_aarav==votes_kabir:
    print("It's a tie between Aarav and Kabir! Meena ma'am will decide.")
else:
    print("It's a tie between Diya and Kabir! Meena ma'am will decide.")
