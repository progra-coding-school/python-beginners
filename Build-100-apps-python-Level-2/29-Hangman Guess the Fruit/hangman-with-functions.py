
# Hangman - Guess the Fruit Using Functions

import random

# Game settings (constants)
MAX_LIVES = 6
HINT_AT_LIVES = 3
POINTS_PER_LIFE = 10


def get_fruits():

    # Fruit -> hint
    fruits = {
        "mango": "The king of fruits. Yellow and juicy in summer.",
        "banana": "Long, yellow and gives quick energy.",
        "guava": "Green outside, eaten with salt and chilli powder.",
        "papaya": "Orange inside with lots of black seeds.",
        "jackfruit": "The biggest fruit that grows on a tree. Very spiky!",
        "pomegranate": "Full of tiny red juicy seeds.",
        "watermelon": "Green outside, red inside. Best in summer.",
        "sapota": "Brown and very sweet. Also called chikoo."
    }
    return fruits


def pick_fruit(fruits):
    word = random.choice(list(fruits.keys()))
    hint = fruits[word]
    return word, hint


def build_display(word, guessed):

    # Letter if guessed, otherwise _
    display = ""
    for letter in word:
        if letter in guessed:
            display = display + letter + " "
        else:
            display = display + "_ "
    return display


def show_status(word, guessed, wrong_letters, lives, hint):
    print("\nWord :", build_display(word, guessed))
    print("Lives:", "♥ " * lives)

    if len(wrong_letters) > 0:
        print("Wrong letters:", ", ".join(wrong_letters))

    if lives <= HINT_AT_LIVES:
        print("Hint :", hint)


def get_letter(guessed, wrong_letters):

    # Keep asking until we get a new, single letter
    while True:
        letter = input("Guess a letter: ").strip().lower()

        if len(letter) != 1 or not letter.isalpha():
            print("Please type ONE letter (a-z).")
        elif letter in guessed or letter in wrong_letters:
            print("You already guessed '" + letter + "'. Try another letter.")
        else:
            return letter


def is_word_found(word, guessed):
    for ch in word:
        if ch not in guessed:
            return False
    return True


def get_result(won, lives):
    if won:
        result = "You guessed it! Well done!"
        score = lives * POINTS_PER_LIFE
    else:
        result = "Out of lives! Better luck next time."
        score = 0
    return result, score


def display_report(name, word, result, lives, wrong_letters, score):

    if len(wrong_letters) == 0:
        wrong_text = "None"
    else:
        wrong_text = ", ".join(wrong_letters)

    print("\n----- GAME REPORT -----")
    print("Player:", name)
    print("Fruit:", word.upper())
    print("Result:", result)
    print("Lives Left:", lives, "/", MAX_LIVES)
    print("Wrong Letters:", wrong_text)
    print("Score:", score, "/", MAX_LIVES * POINTS_PER_LIFE)


# Main Program

fruits = get_fruits()
word, hint = pick_fruit(fruits)

print("----- HANGMAN: GUESS THE FRUIT -----")
print("I am thinking of a fruit with", len(word), "letters.")
print("You have", MAX_LIVES, "lives. Guess one letter at a time!")

name = input("\nEnter your name: ")

lives = MAX_LIVES
guessed = []
wrong_letters = []
won = False

while lives > 0:

    show_status(word, guessed, wrong_letters, lives, hint)

    letter = get_letter(guessed, wrong_letters)

    if letter in word:
        guessed.append(letter)
        print("Yes! '" + letter + "' appears", word.count(letter), "time(s).")
    else:
        wrong_letters.append(letter)
        lives = lives - 1
        print("No '" + letter + "' in the fruit. You lost a life!")

    if is_word_found(word, guessed):
        won = True
        break

result, score = get_result(won, lives)

display_report(name, word, result, lives, wrong_letters, score)
