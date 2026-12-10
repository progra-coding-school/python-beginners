print("=== Name Magic ===")

name=input("Enter your full name : ")
print("Name: ",name)

vowels=0
consonants=0
spaces=0

for letter in name.lower():
    if letter in "aeiou":
        vowels=vowels+1
    elif letter==" ":
        spaces=spaces+1
    elif letter>="a" and letter<="z":
        consonants=consonants+1

print()
print("--- Name Magic Report ---")
print("Name in capitals  :",name.upper())
print("Total letters     :",vowels+consonants)
print("Vowels            :",vowels)
print("Consonants        :",consonants)
print("Number of words   :",spaces+1)
print("First letter      :",name[0].upper())
print("Last letter       :",name[-1].upper())

if vowels>consonants:
    print("Magic message: Your name is full of VOWELS. It sounds musical!")
elif vowels==consonants:
    print("Magic message: Perfect balance! Same vowels and consonants.")
else:
    print("Magic message: Your name is full of CONSONANTS. It sounds strong!")
