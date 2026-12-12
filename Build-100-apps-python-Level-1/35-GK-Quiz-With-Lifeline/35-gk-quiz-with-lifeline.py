import random

questions=[
    {"question":"What is the capital of India?",
     "options":["Mumbai","New Delhi","Chennai","Kolkata"],"answer":"B"},
    {"question":"Which is the national animal of India?",
     "options":["Lion","Elephant","Tiger","Peacock"],"answer":"C"},
    {"question":"How many states does India have?",
     "options":["28","25","30","36"],"answer":"A"},
    {"question":"Which river is the longest in India?",
     "options":["Godavari","Kaveri","Yamuna","Ganga"],"answer":"D"},
    {"question":"Who wrote India's national anthem?",
     "options":["Rabindranath Tagore","Mahatma Gandhi","Subramania Bharati","Sarojini Naidu"],"answer":"A"},
    {"question":"What is the name of India's mission that landed near the Moon's south pole in 2023?",
     "options":["Mangalyaan","Chandrayaan-3","Gaganyaan","Aditya-L1"],"answer":"B"}
]

prizes=[100,200,500,1000,5000,10000]
letters=["A","B","C","D"]

print("=== GK Quiz Champion ===")
print("Answer A, B, C or D. One wrong answer and the game is over!")
print("Type L to use your 50-50 lifeline (only once). Type Q to quit and keep your points.")

name=input("Enter your name : ")
points=0
lifeline_used=False

for number in range(len(questions)):
    q=questions[number]
    print()
    print("--- Question",number+1,"for",prizes[number],"points ---")
    print(q["question"])
    for i in range(4):
        print(" ",letters[i]+".",q["options"][i])

    answer=input("Your answer : ").strip().upper()

    if answer=="L":
        if lifeline_used==True:
            print("You have already used your lifeline!")
        else:
            lifeline_used=True
            wrong=[]
            for letter in letters:
                if letter!=q["answer"]:
                    wrong.append(letter)
            keep=random.choice(wrong)
            print("50-50! Two wrong answers are gone. The answer is one of these:")
            for i in range(4):
                if letters[i]==q["answer"] or letters[i]==keep:
                    print(" ",letters[i]+".",q["options"][i])
        answer=input("Your answer : ").strip().upper()

    while answer not in ["A","B","C","D","Q"]:
        answer=input("Please type A, B, C, D or Q : ").strip().upper()

    if answer=="Q":
        print("You decided to quit. Smart move!")
        break
    elif answer==q["answer"]:
        points=prizes[number]
        print("CORRECT! You now have",points,"points.")
    else:
        correct_index=letters.index(q["answer"])
        print("Wrong! The answer was",q["answer"]+".",q["options"][correct_index])
        points=0
        break

print()
print("--- Game Over ---")
if points==prizes[-1]:
    print("AMAZING,",name+"! You answered every question. You are the GK CHAMPION with",points,"points!")
else:
    print(name+", you leave with",points,"points.")
