import random

print("=== Fruit Word Guess Game ===")
print("I am thinking of a fruit. Guess it one letter at a time!")

fruits=["mango","banana","guava","papaya","jackfruit","pomegranate","watermelon","grapes","sapota","coconut"]
secret=random.choice(fruits)

guessed_letters=[]
lives=6
won=False
alphabet="abcdefghijklmnopqrstuvwxyz"

print("The fruit has",len(secret),"letters. You have",lives,"lives.")

while lives>0 and won==False:
    display=""
    for letter in secret:
        if letter in guessed_letters:
            display=display+letter+" "
        else:
            display=display+"_ "
    print()
    print("Word  :",display)
    print("Lives :",lives)

    guess=input("Guess a letter : ")
    guess=guess.lower()

    if len(guess)!=1 or guess not in alphabet:
        print("Please type just ONE letter.")
    elif guess in guessed_letters:
        print("You already guessed",guess+". Try a different letter.")
    else:
        guessed_letters.append(guess)
        if guess in secret:
            print("Yes!",guess,"is in the word.")
        else:
            lives=lives-1
            print("Sorry,",guess,"is not in the word. You lost a life.")

    won=True
    for letter in secret:
        if letter not in guessed_letters:
            won=False

print()
if won==True:
    print("YOU WIN! The fruit is",secret.upper()+"!")
    print("You had",lives,"lives left.")
else:
    print("GAME OVER! The fruit was",secret.upper())
