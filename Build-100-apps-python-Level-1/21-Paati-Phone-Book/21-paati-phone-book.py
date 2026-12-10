print("=== Paati's Phone Book ===")

contacts={
    "Amma":"9876500001",
    "Appa":"9876500002",
    "Aarav":"9876500003",
    "Diya":"9876500004"
}

choice=""

while choice!="5":
    print()
    print("--- Menu ---")
    print("1. Find a number")
    print("2. Add a new contact")
    print("3. Delete a contact")
    print("4. Show all contacts")
    print("5. Exit")
    choice=input("Enter your choice (1-5) : ")

    if choice=="1":
        name=input("Whose number do you want? : ")
        name=name.title()
        if name in contacts:
            print(name+"'s number is",contacts[name])
        else:
            print("Sorry,",name,"is not in the phone book.")
    elif choice=="2":
        name=input("Enter the name : ")
        name=name.title()
        number=input("Enter the 10-digit phone number : ")
        if name=="":
            print("The name cannot be empty!")
        elif len(number)!=10 or number.isdigit()==False:
            print("Invalid number! A phone number must have exactly 10 digits.")
        elif name in contacts:
            contacts[name]=number
            print(name+"'s number has been UPDATED.")
        else:
            contacts[name]=number
            print(name,"has been added to the phone book.")
    elif choice=="3":
        name=input("Whose contact do you want to delete? : ")
        name=name.title()
        if name in contacts:
            del contacts[name]
            print(name,"has been deleted.")
        else:
            print("Sorry,",name,"is not in the phone book.")
    elif choice=="4":
        if len(contacts)==0:
            print("The phone book is empty.")
        else:
            print("--- All Contacts (A to Z) ---")
            for name in sorted(contacts):
                print(name,":",contacts[name])
            print("Total contacts :",len(contacts))
    elif choice=="5":
        print("Bye, Paati! Call us soon!")
    else:
        print("Invalid choice! Please enter 1, 2, 3, 4 or 5.")
