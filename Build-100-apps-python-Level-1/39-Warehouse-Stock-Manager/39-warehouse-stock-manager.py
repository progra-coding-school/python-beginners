def get_quantity(message):
    while True:
        text=input(message)
        if text.isdigit() and int(text)>0:
            return int(text)
        print("Please type a whole number bigger than 0.")

def get_item(stock):
    while True:
        item=input("Item name : ").strip().lower()
        if item in stock:
            return item
        print("No such item in the warehouse. Items are :",", ".join(stock.keys()))

def show_stock(stock):
    print()
    print("ITEM            QUANTITY")
    print("------------------------")
    for item in stock:
        print(item.ljust(15),stock[item])
    print()


REORDER_LEVEL=20

stock={"notebook":120,"pen":300,"pencil":250,"eraser":40,"scale":15}

print("=== Warehouse Stock Manager ===")
print("Sri Ganesh Stationery Wholesale, Chennai")

while True:
    print()
    print("1. View stock")
    print("2. Stock IN  (goods received from the factory)")
    print("3. Stock OUT (order sent to a shop)")
    print("4. Low stock report")
    print("5. Add a new item")
    print("6. Exit")
    choice=input("Choose 1 to 6 : ")

    if choice=="1":
        show_stock(stock)

    elif choice=="2":
        item=get_item(stock)
        quantity=get_quantity("Quantity received : ")
        stock[item]=stock[item]+quantity
        print("Done!",item,"is now",stock[item])

    elif choice=="3":
        item=get_item(stock)
        quantity=get_quantity("Quantity to send : ")
        if quantity>stock[item]:
            print("Sorry! Only",stock[item],item,"in the warehouse. Order NOT sent.")
        else:
            stock[item]=stock[item]-quantity
            print("Order sent!",item,"left :",stock[item])
            if stock[item]<REORDER_LEVEL:
                print("WARNING:",item,"is running low. Please reorder from the factory.")

    elif choice=="4":
        low_items=[]
        for item in stock:
            if stock[item]<REORDER_LEVEL:
                low_items.append(item)
        if len(low_items)==0:
            print("All items have enough stock.")
        else:
            print("Items below",REORDER_LEVEL,":")
            for item in low_items:
                print(" -",item,"(",stock[item],"left )")

    elif choice=="5":
        item=input("New item name : ").strip().lower()
        if item=="":
            print("Item name cannot be empty.")
        elif item in stock:
            print(item,"is already in the warehouse. Use Stock IN instead.")
        else:
            stock[item]=get_quantity("Starting quantity : ")
            print(item,"added to the warehouse.")

    elif choice=="6":
        print("Closing the warehouse system. Goodbye!")
        break

    else:
        print("Please choose a number from 1 to 6.")
