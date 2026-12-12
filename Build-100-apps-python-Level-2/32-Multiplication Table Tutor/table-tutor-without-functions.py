
# Multiplication Table Tutor

import random
import time

# Settings (constants)
LOWEST_TABLE = 2
HIGHEST_TABLE = 20
MAX_QUESTIONS = 20
FAST_SECONDS = 5

print("----- MULTIPLICATION TABLE TUTOR -----")
name = input("Enter your name: ")

# FROM table
while True:
    try:
        from_table = int(input("Practise tables FROM (2-20): "))
        if LOWEST_TABLE <= from_table <= HIGHEST_TABLE:
            break
        print("Please enter a number from 2 to 20.")
    except ValueError:
        print("Please enter a whole number.")

# TO table (must not be smaller than FROM)
while True:
    try:
        to_table = int(input("Practise tables TO (" + str(from_table) + "-20): "))
        if from_table <= to_table <= HIGHEST_TABLE:
            break
        print("Please enter a number from", from_table, "to 20.")
    except ValueError:
        print("Please enter a whole number.")

# Number of questions
while True:
    try:
        total_questions = int(input("How many questions (1-20)? "))
        if 1 <= total_questions <= MAX_QUESTIONS:
            break
        print("Please enter a number from 1 to 20.")
    except ValueError:
        print("Please enter a whole number.")

correct = 0
mistakes = []            # wrong answers
table_mistakes = {}      # table -> number of mistakes
total_time = 0

print("\nLet's start! Answer as fast as you can.")

for number in range(1, total_questions + 1):

    table = random.randint(from_table, to_table)
    multiplier = random.randint(1, 10)
    answer = table * multiplier

    start = time.time()

    # Get a whole-number answer
    while True:
        try:
            reply = int(input("\nQ" + str(number) + ": " + str(table) + " x " + str(multiplier) + " = "))
            break
        except ValueError:
            print("Please type a number.")

    time_taken = time.time() - start
    total_time = total_time + time_taken

    if reply == answer:
        correct = correct + 1
        print("Correct! (", round(time_taken, 1), "sec )")
    else:
        print("Oops! The answer is", answer)
        mistakes.append(str(table) + " x " + str(multiplier) + " = " + str(answer) +
                        " (you said " + str(reply) + ")")

        # Count the mistake for this table
        if table in table_mistakes:
            table_mistakes[table] = table_mistakes[table] + 1
        else:
            table_mistakes[table] = 1


# Results
percentage = correct / total_questions * 100
average_time = total_time / total_questions

if percentage == 100 and average_time < FAST_SECONDS:
    rank = "Maths Wizard!"
elif percentage >= 80:
    rank = "Table Star!"
elif percentage >= 50:
    rank = "Getting There!"
else:
    rank = "Practise Daily!"

print("\n----- PRACTICE REPORT -----")
print("Name:", name)
print("Tables Practised:", from_table, "to", to_table)
print("Score:", correct, "/", total_questions, "(", round(percentage), "% )")
print("Total Time:", round(total_time, 1), "sec | Average:", round(average_time, 1), "sec per question")
print("Rank:", rank)

if len(mistakes) == 0:
    print("\nNo mistakes. Excellent work!")
else:
    print("\nYour Mistakes:")
    for mistake in mistakes:
        print("  -", mistake)

    # Find the weakest table (most mistakes)
    weakest = 0
    most = 0
    for table in table_mistakes:
        if table_mistakes[table] > most:
            most = table_mistakes[table]
            weakest = table

    print("\nWeakest Table:", weakest, "(", most, "mistake(s) ) - Revise it:")
    for i in range(1, 11):
        print("  ", weakest, "x", i, "=", weakest * i)
