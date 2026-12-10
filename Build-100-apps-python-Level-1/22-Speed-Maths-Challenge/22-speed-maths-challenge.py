import random
import time

print("=== Speed Maths Challenge ===")
print("Answer 5 questions as FAST as you can!")

name=input("Enter your name : ")
input("Press Enter when you are ready to start...")

score=0
start_time=time.time()

for question in range(1,6):
    operation=random.choice(["+","-","x"])

    if operation=="+":
        number1=random.randint(10,50)
        number2=random.randint(10,50)
        correct_answer=number1+number2
    elif operation=="-":
        number1=random.randint(20,60)
        number2=random.randint(1,number1)
        correct_answer=number1-number2
    else:
        number1=random.randint(2,10)
        number2=random.randint(2,10)
        correct_answer=number1*number2

    answer=input("Q"+str(question)+". "+str(number1)+" "+operation+" "+str(number2)+" = ")

    if answer==str(correct_answer):
        print("Correct!")
        score=score+1
    else:
        print("Wrong! The answer is",correct_answer)

end_time=time.time()
time_taken=round(end_time-start_time)

print()
print("--- Challenge Result for",name,"---")
print("Score      :",score,"out of 5")
print("Time taken :",time_taken,"seconds")

if score==5 and time_taken<=30:
    print("Badge: LIGHTNING BRAIN! All correct and super fast!")
elif score==5:
    print("Badge: MATHS STAR! All correct. Now try to be faster!")
elif score>=3:
    print("Badge: GOOD WORK! Practise a little more.")
else:
    print("Badge: KEEP TRYING! Slow down and check your answers.")
