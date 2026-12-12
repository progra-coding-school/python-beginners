def show_menu_card():
    print("MENU CARD")
    for code in MENU:
        print(" ",code,".",MENU[code][0].ljust(14),"Rs.",MENU[code][1])

def show_board(pending,ready):
    print()
    print("================ KITCHEN BOARD ================")
    print("COOKING (oldest first):")
    if len(pending)==0:
        print("  (nothing)")
    for order in pending:
        print("  Order",order["number"],"| Table",order["table"],"|",", ".join(order["dishes"]))
    print("READY TO SERVE:")
    if len(ready)==0:
        print("  (nothing)")
    for order in ready:
        print("  Order",order["number"],"| Table",order["table"],"|",", ".join(order["dishes"]))
    print("===============================================")


MENU={"1":["Masala Dosa",80],"2":["Idli (2)",40],"3":["Pongal",60],"4":["Poori",70],"5":["Filter Coffee",30]}

pending=[]
ready=[]
next_order=1
served=0
sales=0

print("=== Restaurant Kitchen Order Board ===")
print("Annapoorna Tiffin Centre, Coimbatore")

while True:
    print()
    print("1. Take a new order (waiter)")
    print("2. Order cooked, move to READY (chef)")
    print("3. Serve a ready order (waiter)")
    print("4. Show kitchen board")
    print("5. Close the restaurant")
    choice=input("Choose 1 to 5 : ")

    if choice=="1":
        table=input("Table number (1 to 10) : ")
        if table not in ["1","2","3","4","5","6","7","8","9","10"]:
            print("We only have tables 1 to 10.")
            continue
        show_menu_card()
        dishes=[]
        bill=0
        while True:
            code=input("Dish code (press Enter when done) : ").strip()
            if code=="":
                break
            if code in MENU:
                dishes.append(MENU[code][0])
                bill=bill+MENU[code][1]
                print("  Added",MENU[code][0])
            else:
                print("  No such dish code.")
        if len(dishes)==0:
            print("No dishes chosen. Order cancelled.")
        else:
            pending.append({"number":next_order,"table":table,"dishes":dishes,"bill":bill})
            print("Order",next_order,"sent to the kitchen. Bill : Rs.",bill)
            next_order=next_order+1

    elif choice=="2":
        if len(pending)==0:
            print("Nothing is cooking right now.")
        else:
            order=pending.pop(0)
            ready.append(order)
            print("DING! Order",order["number"],"for table",order["table"],"is READY.")

    elif choice=="3":
        if len(ready)==0:
            print("No orders are ready yet.")
        else:
            number=input("Order number to serve : ")
            found=False
            for order in ready:
                if str(order["number"])==number:
                    ready.remove(order)
                    served=served+1
                    sales=sales+order["bill"]
                    print("Order",number,"served to table",order["table"]+". Enjoy your meal!")
                    found=True
                    break
            if found==False:
                print("That order is not ready.")

    elif choice=="4":
        show_board(pending,ready)

    elif choice=="5":
        if len(pending)>0 or len(ready)>0:
            print("Wait! Some orders are not served yet.")
            show_board(pending,ready)
        else:
            print("Orders served today :",served)
            print("Total sales today   : Rs.",sales)
            print("Restaurant closed. Goodbye!")
            break

    else:
        print("Please choose a number from 1 to 5.")
