print("=== Essay Word Counter ===")

essay=input("Type your essay (in one line) : ")
target=input("How many words did your teacher ask for? : ")
target=int(target)

words=essay.split()
word_count=len(words)

if word_count==0:
    print("You did not type anything! Please write your essay first.")
else:
    sentences=essay.count(".")+essay.count("!")+essay.count("?")

    longest_word=""
    letters=0
    for word in words:
        clean_word=word.strip(".,!?")
        letters=letters+len(clean_word)
        if len(clean_word)>len(longest_word):
            longest_word=clean_word

    print()
    print("--- Essay Report ---")
    print("Number of words     :",word_count)
    print("Number of sentences :",sentences)
    print("Number of letters   :",letters)
    print("Longest word        :",longest_word,"(",len(longest_word),"letters )")
    print("Average word length :",letters//word_count,"letters")
    print()

    if word_count>=target:
        print("Target reached! You wrote",word_count-target,"words more than",str(target)+". Well done!")
    else:
        print("Keep writing! You need",target-word_count,"more words to reach",str(target)+".")

    search=input("Which word do you want to count? : ")
    search=search.lower()
    times=0
    for word in words:
        if word.lower().strip(".,!?")==search:
            times=times+1
    print("The word '"+search+"' appears",times,"times.")
