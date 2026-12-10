
# GK Quiz Champ Using Functions

import random

# Game settings (constants)
POINTS_CORRECT = 10
STREAK_BONUS = 5
STREAK_TARGET = 3
LETTERS = ["A", "B", "C", "D"]


def get_questions():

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
    return questions


def show_rules():
    print("----- GK QUIZ CHAMP -----")
    print("Answer with A, B, C or D.")
    print("Lifelines (once each): H = Hint, S = Skip")
    print("Correct = +10 | 3 correct in a row = +5 bonus!")


def show_question(number, q, hint_used, skip_used):

    print("\nQuestion", number, ":", q["question"])
    for i in range(len(q["options"])):
        print("  ", LETTERS[i] + ".", q["options"][i])

    # Show the lifelines that are still left
    if not hint_used:
        print("   (H = Hint available)")
    if not skip_used:
        print("   (S = Skip available)")


def get_answer(q, hint_used, skip_used):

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

    return answer, hint_used, skip_used


def get_correct_option(q):
    correct_option = q["options"][LETTERS.index(q["answer"])]
    return correct_option


def check_answer(answer, q, streak):

    # Returns: what happened, points earned, the new streak
    if answer == "S":
        print("Skipped. No points.")
        return "skipped", 0, 0

    if answer == q["answer"]:
        streak = streak + 1
        points = POINTS_CORRECT
        print("Correct! +", POINTS_CORRECT)

        if streak % STREAK_TARGET == 0:
            points = points + STREAK_BONUS
            print("STREAK BONUS!", streak, "in a row! +", STREAK_BONUS)

        return "correct", points, streak

    print("Wrong! The correct answer is", q["answer"] + ".", get_correct_option(q))
    return "wrong", 0, 0


def get_title(correct, total):

    percentage = correct / total * 100

    if correct == total:
        title = "QUIZ CHAMP!"
    elif percentage >= 60:
        title = "Smart Thinker!"
    elif percentage >= 40:
        title = "Good Try!"
    else:
        title = "Keep Learning!"

    return percentage, title


def get_lifelines_text(hint_used, skip_used):

    lifelines = []
    if hint_used:
        lifelines.append("Hint")
    if skip_used:
        lifelines.append("Skip")

    if len(lifelines) == 0:
        return "None"
    return ", ".join(lifelines)


def display_report(name, score, correct, wrong, skipped, percentage, title,
                   lifelines_text, mistakes):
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


# Main Program

questions = get_questions()

show_rules()

name = input("\nEnter your name: ")

score = 0
correct = 0
wrong = 0
skipped = 0
streak = 0
hint_used = False
skip_used = False
mistakes = []

number = 1

for q in questions:

    show_question(number, q, hint_used, skip_used)

    answer, hint_used, skip_used = get_answer(q, hint_used, skip_used)

    outcome, points, streak = check_answer(answer, q, streak)

    score = score + points

    if outcome == "correct":
        correct = correct + 1
    elif outcome == "wrong":
        wrong = wrong + 1
        mistakes.append(q["question"] + " -> " + get_correct_option(q))
    else:
        skipped = skipped + 1

    print("Score:", score)
    number = number + 1

percentage, title = get_title(correct, len(questions))

lifelines_text = get_lifelines_text(hint_used, skip_used)

display_report(name, score, correct, wrong, skipped, percentage, title,
               lifelines_text, mistakes)
