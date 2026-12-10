print("=== Amma's Grocery List Manager ===")

grocery_list=[]
choice=""

while choice!="5":
    print()
    print("--- Menu ---")
    print("1. Add an item")
    print("2. Remove an item")
    print("3. Show the list")
    print("4. Check if an item is on the list")
    print("5. Exit")
    choice=input("Enter your choice (1-5) : ")

    if choice=="1":
        item=input("Enter the item to add : ")
        item=item.lower()
        if item=="":
            print("You did not type anything!")
        elif item in grocery_list:
            print(item,"is already on the list.")
        else:
            grocery_list.append(item)
            print(item,"added. Items on the list :",len(grocery_list))
    elif choice=="2":
        item=input("Enter the item to remove : ")
        item=item.lower()
        if item in grocery_list:
            grocery_list.remove(item)
            print(item,"removed. Items on the list :",len(grocery_list))
        else:
            print(item,"is not on the list.")
    elif choice=="3":
        if len(grocery_list)==0:
            print("The list is empty. Add some items first!")
        else:
            print("--- Grocery List ---")
            number=1
            for item in grocery_list:
                print(str(number)+".",item)
                number=number+1
            print("Total items :",len(grocery_list))
    elif choice=="4":
        item=input("Enter the item to check : ")
        item=item.lower()
        if item in grocery_list:
            print("Yes!",item,"is on the list.")
        else:
            print("No,",item,"is not on the list.")
    elif choice=="5":
        print("Happy shopping, Amma! Bye!")
    else:
        print("Invalid choice! Please enter 1, 2, 3, 4 or 5.")
