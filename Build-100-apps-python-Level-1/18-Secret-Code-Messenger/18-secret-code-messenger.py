print("=== Secret Code Messenger ===")
print("1. Make a secret code (encode)")
print("2. Read a secret code (decode)")

choice=input("Enter your choice (1 or 2) : ")

if choice!="1" and choice!="2":
    print("Invalid choice! Please enter 1 or 2.")
else:
    message=input("Enter the message : ")
    key=input("Enter the secret key (1 to 25) : ")
    key=int(key)

    if key<1 or key>25:
        print("Invalid key! The key must be from 1 to 25.")
    else:
        if choice=="2":
            key=-key

        alphabet="abcdefghijklmnopqrstuvwxyz"
        result=""

        for letter in message.lower():
            if letter in alphabet:
                position=alphabet.index(letter)
                new_position=(position+key)%26
                result=result+alphabet[new_position]
            else:
                result=result+letter

        print()
        if choice=="1":
            print("Your secret code :",result)
            print("Tell your friend the key, but keep it a secret from everyone else!")
        else:
            print("The secret message is :",result)
