morse_code={
    "a":".-",   "b":"-...", "c":"-.-.", "d":"-..",  "e":".",
    "f":"..-.", "g":"--.",  "h":"....", "i":"..",   "j":".---",
    "k":"-.-",  "l":".-..", "m":"--",   "n":"-.",   "o":"---",
    "p":".--.", "q":"--.-", "r":".-.",  "s":"...",  "t":"-",
    "u":"..-",  "v":"...-", "w":".--",  "x":"-..-", "y":"-.--",
    "z":"--..",
    "0":"-----", "1":".----", "2":"..---", "3":"...--", "4":"....-",
    "5":".....", "6":"-....", "7":"--...", "8":"---..", "9":"----."
}

letter_for_code={}
for letter in morse_code:
    letter_for_code[morse_code[letter]]=letter


def to_morse(message):
    morse_words=[]
    for word in message.lower().split():
        codes=[]
        for letter in word:
            if letter in morse_code:
                codes.append(morse_code[letter])
            else:
                codes.append("?")
        morse_words.append(" ".join(codes))
    return " / ".join(morse_words)

def from_morse(morse):
    words=[]
    for morse_word in morse.split("/"):
        letters=""
        for code in morse_word.split():
            if code in letter_for_code:
                letters=letters+letter_for_code[code]
            else:
                letters=letters+"?"
        words.append(letters)
    return " ".join(words)


print("=== Morse Code Translator ===")

choice=""

while choice!="3":
    print()
    print("1. Message to Morse code")
    print("2. Morse code to message")
    print("3. Exit")
    choice=input("Enter your choice (1-3) : ")

    if choice=="1":
        message=input("Enter your message : ")
        print("Morse code :",to_morse(message))
    elif choice=="2":
        print("Put a space between letters and a / between words.")
        morse=input("Enter the Morse code : ")
        print("Message :",from_morse(morse).upper())
    elif choice=="3":
        print(to_morse("bye"),"(that means BYE!)")
    else:
        print("Invalid choice! Please enter 1, 2 or 3.")
