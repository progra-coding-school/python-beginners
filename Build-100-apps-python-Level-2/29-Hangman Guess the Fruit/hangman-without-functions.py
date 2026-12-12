
# Hangman - Guess the Fruit

import random

# Game settings (constants)
MAX_LIVES = 6
HINT_AT_LIVES = 3
POINTS_PER_LIFE = 10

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

# The computer picks a secret fruit
word = random.choice(list(fruits.keys()))
hint = fruits[word]

print("----- HANGMAN: GUESS THE FRUIT -----")
print("I am thinking of a fruit with", len(word), "letters.")
print("You have", MAX_LIVES, "lives. Guess one letter at a time!")

name = input("\nEnter your name: ")

lives = MAX_LIVES
guessed = []          # correct letters
wrong_letters = []    # wrong letters
won = False

while lives > 0:

    # Build the word display: letter if guessed, otherwise _
    display = ""
    for letter in word:
        if letter in guessed:
            display = display + letter + " "
        else:
            display = display + "_ "

    print("\nWord :", display)
    print("Lives:", "♥ " * lives)

    if len(wrong_letters) > 0:
        print("Wrong letters:", ", ".join(wrong_letters))

    if lives <= HINT_AT_LIVES:
        print("Hint :", hint)

    # Keep asking until we get a new, single letter
    while True:
        letter = input("Guess a letter: ").strip().lower()

        if len(letter) != 1 or not letter.isalpha():
            print("Please type ONE letter (a-z).")
        elif letter in guessed or letter in wrong_letters:
            print("You already guessed '" + letter + "'. Try another letter.")
        else:
            break

    # Check the letter
    if letter in word:
        guessed.append(letter)
        print("Yes! '" + letter + "' appears", word.count(letter), "time(s).")
    else:
        wrong_letters.append(letter)
        lives = lives - 1
        print("No '" + letter + "' in the fruit. You lost a life!")

    # Has every letter been found?
    all_found = True
    for ch in word:
        if ch not in guessed:
            all_found = False

    if all_found:
        won = True
        break


# Result
if won:
    result = "You guessed it! Well done!"
    score = lives * POINTS_PER_LIFE
else:
    result = "Out of lives! Better luck next time."
    score = 0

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
