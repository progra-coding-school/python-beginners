import random

print("=== Word Scramble Game ===")
print("Unscramble the letters to find the word!")
print("Points: 10 on the 1st try, 5 on the 2nd try, 2 on the 3rd try.")

words={
    "elephant":"The biggest animal on land, with a long trunk",
    "peacock":"India's national bird",
    "tiger":"India's national animal",
    "rangoli":"Colourful patterns drawn in front of the house",
    "monsoon":"The season of heavy rain",
    "cricket":"A game with a bat, a ball and wickets",
    "temple":"A place of worship, often with a tall gopuram",
    "auto":"A three-wheeler that takes you around the city",
    "dosa":"A thin, crispy South Indian breakfast",
    "kite":"It flies in the sky on a string during Sankranti"
}

name=input("Enter your name : ")
total_score=0

round_words=random.sample(list(words),5)

for round_number in range(1,6):
    word=round_words[round_number-1]

    letters=list(word)
    random.shuffle(letters)
    scrambled="".join(letters)
    while scrambled==word:
        random.shuffle(letters)
        scrambled="".join(letters)

    print()
    print("--- Round",round_number,"---")
    print("Scrambled word :",scrambled.upper())

    attempts=0
    solved=False

    while attempts<3 and solved==False:
        guess=input("Your answer : ")
        guess=guess.lower().strip()
        attempts=attempts+1

        if guess==word:
            solved=True
            if attempts==1:
                points=10
            elif attempts==2:
                points=5
            else:
                points=2
            total_score=total_score+points
            print("Correct! +"+str(points),"points")
        elif attempts==1:
            print("Not quite! Here's a hint:",words[word])
        elif attempts==2:
            print("Last try! The word starts with",word[0].upper())

    if solved==False:
        print("Out of tries! The word was",word.upper())

print()
print("--- Game Over ---")
print(name+", your total score is",total_score,"out of 50")

if total_score>=40:
    print("WORD WIZARD! Amazing!")
elif total_score>=20:
    print("WORD EXPLORER! Well played!")
else:
    print("WORD LEARNER! Play again to get better!")
