
# GK Quiz Champ

import random

# Game settings (constants)
POINTS_CORRECT = 10
STREAK_BONUS = 5
STREAK_TARGET = 3
LETTERS = ["A", "B", "C", "D"]

# The question bank: a list of dictionaries
questions = [
    {
        "question": "What is the capital of India?",
        "options": ["Mumbai", "New Delhi", "Kolkata", "Chennai"],
        "answer": "B",
        "hint": "India Gate is in this city."
    },
    {
        "question": "How many players of one team are on the field in cricket?",
        "options": ["9", "10", "11", "12"],
        "answer": "C",
        "hint": "Same as a football team."
    },
    {
        "question": "What is the national animal of India?",
        "options": ["Lion", "Elephant", "Peacock", "Tiger"],
        "answer": "D",
        "hint": "A big cat with stripes."
    },
    {
        "question": "Which planet is called the Red Planet?",
        "options": ["Mars", "Jupiter", "Venus", "Saturn"],
        "answer": "A",
        "hint": "It is the 4th planet from the Sun."
    },
    {
        "question": "How many days are there in a leap year?",
        "options": ["365", "366", "364", "360"],
        "answer": "B",
        "hint": "One day more than a normal year."
    }
]

# Different order every game
random.shuffle(questions)

print("----- GK QUIZ CHAMP -----")
print("Answer with A, B, C or D.")
print("Lifelines (once each): H = Hint, S = Skip")
print("Correct = +10 | 3 correct in a row = +5 bonus!")

name = input("\nEnter your name: ")

score = 0
correct = 0
wrong = 0
skipped = 0
streak = 0
hint_used = False
skip_used = False
mistakes = []          # questions answered wrongly

number = 1

for q in questions:

    # Show the question and its options
    print("\nQuestion", number, ":", q["question"])
    for i in range(len(q["options"])):
        print("  ", LETTERS[i] + ".", q["options"][i])

    # Show the lifelines that are still left
    if not hint_used:
        print("   (H = Hint available)")
    if not skip_used:
        print("   (S = Skip available)")

    # Keep asking until we get a proper answer
    while True:
        answer = input("Your answer: ").strip().upper()

        if answer in LETTERS:
            break

        elif answer == "H" and not hint_used:
            hint_used = True
            print("   Hint:", q["hint"])

        elif answer == "S" and not skip_used:
            skip_used = True
            break

        elif answer == "H" or answer == "S":
            print("   You have already used that lifeline!")

        else:
            print("   Please type A, B, C or D.")

    # Find the text of the correct option
    correct_option = q["options"][LETTERS.index(q["answer"])]

    # Check the answer
    if answer == "S":
        skipped = skipped + 1
        streak = 0
        print("Skipped. No points.")

    elif answer == q["answer"]:
        correct = correct + 1
        streak = streak + 1
        score = score + POINTS_CORRECT
        print("Correct! +", POINTS_CORRECT)

        if streak % STREAK_TARGET == 0:
            score = score + STREAK_BONUS
            print("STREAK BONUS!", streak, "in a row! +", STREAK_BONUS)

    else:
        wrong = wrong + 1
        streak = 0
        print("Wrong! The correct answer is", q["answer"] + ".", correct_option)
        mistakes.append(q["question"] + " -> " + correct_option)

    print("Score:", score)
    number = number + 1


# Final title
total = len(questions)
percentage = correct / total * 100

if correct == total:
    title = "QUIZ CHAMP!"
elif percentage >= 60:
    title = "Smart Thinker!"
elif percentage >= 40:
    title = "Good Try!"
else:
    title = "Keep Learning!"

# Lifelines used
lifelines = []
if hint_used:
    lifelines.append("Hint")
if skip_used:
    lifelines.append("Skip")

if len(lifelines) == 0:
    lifelines_text = "None"
else:
    lifelines_text = ", ".join(lifelines)

print("\n----- QUIZ REPORT -----")
print("Player:", name)
print("Score:", score)
print("Correct:", correct, "| Wrong:", wrong, "| Skipped:", skipped)
print("Percentage:", round(percentage), "%")
print("Title:", title)
print("Lifelines Used:", lifelines_text)

if len(mistakes) > 0:
    print("\nLearn from your mistakes:")
    for mistake in mistakes:
        print("  -", mistake)
