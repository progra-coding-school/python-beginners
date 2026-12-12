
# Multiplication Table Tutor Using Functions

import random
import time

# Settings (constants)
LOWEST_TABLE = 2
HIGHEST_TABLE = 20
MAX_QUESTIONS = 20
FAST_SECONDS = 5


def get_number_in_range(question, low, high):

    # Keep asking until we get a whole number from low to high
    while True:
        try:
            value = int(input(question))
            if low <= value <= high:
                return value
            print("Please enter a number from " + str(low) + " to " + str(high) + ".")
        except ValueError:
            print("Please enter a whole number.")


def get_settings():
    name = input("Enter your name: ")
    from_table = get_number_in_range("Practise tables FROM (2-20): ", LOWEST_TABLE, HIGHEST_TABLE)
    to_table = get_number_in_range("Practise tables TO (" + str(from_table) + "-20): ",
                                   from_table, HIGHEST_TABLE)
    total_questions = get_number_in_range("How many questions (1-20)? ", 1, MAX_QUESTIONS)
    return name, from_table, to_table, total_questions


def ask_question(number, table, multiplier):

    # Returns the player's reply and the time taken
    start = time.time()

    while True:
        try:
            reply = int(input("\nQ" + str(number) + ": " + str(table) + " x " + str(multiplier) + " = "))
            break
        except ValueError:
            print("Please type a number.")

    time_taken = time.time() - start
    return reply, time_taken


def add_mistake(table_mistakes, table):
    if table in table_mistakes:
        table_mistakes[table] = table_mistakes[table] + 1
    else:
        table_mistakes[table] = 1


def get_rank(percentage, average_time):
    if percentage == 100 and average_time < FAST_SECONDS:
        return "Maths Wizard!"
    elif percentage >= 80:
        return "Table Star!"
    elif percentage >= 50:
        return "Getting There!"
    else:
        return "Practise Daily!"


def find_weakest_table(table_mistakes):
    weakest = 0
    most = 0
    for table in table_mistakes:
        if table_mistakes[table] > most:
            most = table_mistakes[table]
            weakest = table
    return weakest, most


def print_table(table):
    for i in range(1, 11):
        print("  ", table, "x", i, "=", table * i)


def display_report(name, from_table, to_table, correct, total_questions,
                   total_time, mistakes, table_mistakes):

    percentage = correct / total_questions * 100
    average_time = total_time / total_questions

    print("\n----- PRACTICE REPORT -----")
    print("Name:", name)
    print("Tables Practised:", from_table, "to", to_table)
    print("Score:", correct, "/", total_questions, "(", round(percentage), "% )")
    print("Total Time:", round(total_time, 1), "sec | Average:", round(average_time, 1), "sec per question")
    print("Rank:", get_rank(percentage, average_time))

    if len(mistakes) == 0:
        print("\nNo mistakes. Excellent work!")
    else:
        print("\nYour Mistakes:")
        for mistake in mistakes:
            print("  -", mistake)

        weakest, most = find_weakest_table(table_mistakes)
        print("\nWeakest Table:", weakest, "(", most, "mistake(s) ) - Revise it:")
        print_table(weakest)


# Main Program

print("----- MULTIPLICATION TABLE TUTOR -----")

name, from_table, to_table, total_questions = get_settings()

correct = 0
mistakes = []
table_mistakes = {}
total_time = 0

print("\nLet's start! Answer as fast as you can.")

for number in range(1, total_questions + 1):

    table = random.randint(from_table, to_table)
    multiplier = random.randint(1, 10)
    answer = table * multiplier

    reply, time_taken = ask_question(number, table, multiplier)
    total_time = total_time + time_taken

    if reply == answer:
        correct = correct + 1
        print("Correct! (", round(time_taken, 1), "sec )")
    else:
        print("Oops! The answer is", answer)
        mistakes.append(str(table) + " x " + str(multiplier) + " = " + str(answer) +
                        " (you said " + str(reply) + ")")
        add_mistake(table_mistakes, table)

display_report(name, from_table, to_table, correct, total_questions,
               total_time, mistakes, table_mistakes)
