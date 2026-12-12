import datetime

diary_file="my_diary.txt"

def read_entries():
    try:
        file=open(diary_file,"r")
        lines=file.readlines()
        file.close()
        return lines
    except FileNotFoundError:
        return []


print("=== My Daily Diary ===")

choice=""

while choice!="5":
    print()
    print("1. Write today's entry")
    print("2. Read all entries")
    print("3. Search my diary")
    print("4. Count my entries")
    print("5. Exit")
    choice=input("Enter your choice (1-5) : ")

    if choice=="1":
        entry=input("Dear Diary, today... : ")
        entry=entry.strip()
        if entry=="":
            print("You did not write anything!")
        else:
            today=str(datetime.date.today())
            file=open(diary_file,"a")
            file.write(today+" | "+entry+"\n")
            file.close()
            print("Saved! Your entry will still be here tomorrow.")
    elif choice=="2":
        entries=read_entries()
        if len(entries)==0:
            print("Your diary is empty. Write your first entry!")
        else:
            print("--- My Diary ---")
            for line in entries:
                print(line.strip())
    elif choice=="3":
        word=input("Which word do you want to find? : ")
        word=word.strip().lower()
        found=0
        for line in read_entries():
            if word!="" and word in line.lower():
                print(line.strip())
                found=found+1
        print("Entries found :",found)
    elif choice=="4":
        print("You have written",len(read_entries()),"entries so far.")
    elif choice=="5":
        print("Goodbye! See you tomorrow, Diary!")
    else:
        print("Invalid choice! Please enter 1, 2, 3, 4 or 5.")
