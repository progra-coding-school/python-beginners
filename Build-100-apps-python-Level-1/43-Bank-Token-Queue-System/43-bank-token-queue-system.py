def show_queue(queue):
    if len(queue)==0:
        print("Nobody is waiting.")
    else:
        print("Waiting :",len(queue),"customer(s)")
        position=1
        for customer in queue:
            print(" ",position,". Token",customer[0],"-",customer[1],"(",customer[2],")")
            position=position+1


SERVICES={"1":"Deposit","2":"Withdrawal","3":"Passbook update"}
MINUTES_PER_CUSTOMER=5

queue=[]
next_token=101
served=0

print("=== Bank Token Queue System ===")
print("Bharat Co-operative Bank, Madurai Branch")

while True:
    print()
    print("1. Take a token (customer)")
    print("2. Call next customer (cashier)")
    print("3. Show waiting list")
    print("4. Close the counter for the day")
    choice=input("Choose 1 to 4 : ")

    if choice=="1":
        name=input("Customer name : ").strip()
        if name=="":
            print("Name cannot be empty.")
            continue
        print("Service: 1. Deposit  2. Withdrawal  3. Passbook update")
        service=input("Choose service : ")
        while service not in SERVICES:
            service=input("Please choose 1, 2 or 3 : ")
        people_ahead=len(queue)
        queue.append([next_token,name,SERVICES[service]])
        print("Your token number is",next_token)
        print("People ahead of you :",people_ahead)
        print("Approximate waiting time :",people_ahead*MINUTES_PER_CUSTOMER,"minutes")
        next_token=next_token+1

    elif choice=="2":
        if len(queue)==0:
            print("No customers waiting. Cashier can have a cup of tea!")
        else:
            customer=queue.pop(0)
            served=served+1
            print("*** TOKEN",customer[0],"PLEASE COME TO COUNTER 1 ***")
            print(customer[1],"-",customer[2])
            print("Still waiting :",len(queue))

    elif choice=="3":
        show_queue(queue)

    elif choice=="4":
        print("Customers served today :",served)
        if len(queue)>0:
            print("Sorry!",len(queue),"customer(s) still waiting. Please come tomorrow.")
        print("Counter closed. Goodbye!")
        break

    else:
        print("Please choose a number from 1 to 4.")
