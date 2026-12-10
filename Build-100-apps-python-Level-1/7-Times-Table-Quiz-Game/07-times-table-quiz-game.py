import random

print("=== Times Table Quiz Game ===")

name=input("What is your name? : ")
table=input("Which table do you want to practise? : ")
table=int(table)

score=0

print()
print("Let's go,",name+"! Answer 10 questions from the",table,"table.")
print()

for question in range(1,11):
    number=random.randint(1,10)
    correct_answer=table*number

    answer=input("Q"+str(question)+". What is "+str(table)+" x "+str(number)+" ? : ")
    answer=int(answer)

    if answer==correct_answer:
        print("Correct! Well done!")
        score=score+1
    else:
        print("Oops! The correct answer is",correct_answer)

print()
print("--- Quiz Over ---")
print(name+", your score is",score,"out of 10")

if score==10:
    print("Badge: TABLES CHAMPION! A perfect score!")
elif score>=7:
    print("Badge: GOOD TRY! Just a little more practice.")
else:
    print("Badge: KEEP PRACTISING! You can do it!")
