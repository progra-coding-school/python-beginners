def get_tracking_id(parcels):
    tracking_id=input("Tracking ID : ").strip().upper()
    if tracking_id in parcels:
        return tracking_id
    print("No parcel found with ID",tracking_id)
    return ""

def show_parcel(tracking_id,parcel):
    print()
    print("Tracking ID :",tracking_id)
    print("Receiver    :",parcel["receiver"])
    print("City        :",parcel["city"])
    print("Status      :",parcel["status"])
    step=STATUSES.index(parcel["status"])
    line=""
    for number in range(len(STATUSES)):
        if number<=step:
            line=line+"[X] "+STATUSES[number]+"  "
        else:
            line=line+"[ ] "+STATUSES[number]+"  "
    print(line)


STATUSES=["Booked","In Transit","Out for Delivery","Delivered"]

parcels={
    "SWF1001":{"receiver":"Meera","city":"Madurai","status":"In Transit"},
    "SWF1002":{"receiver":"Joseph","city":"Coimbatore","status":"Delivered"}
}
next_number=1003

print("=== Courier Parcel Tracker ===")
print("SwiftParcel Couriers, Chennai Hub")

while True:
    print()
    print("1. Book a new parcel")
    print("2. Track a parcel")
    print("3. Update parcel status (move to next step)")
    print("4. Show all parcels")
    print("5. Exit")
    choice=input("Choose 1 to 5 : ")

    if choice=="1":
        receiver=input("Receiver name : ").strip()
        city=input("City : ").strip()
        if receiver=="" or city=="":
            print("Name and city cannot be empty.")
        else:
            tracking_id="SWF"+str(next_number)
            next_number=next_number+1
            parcels[tracking_id]={"receiver":receiver,"city":city,"status":"Booked"}
            print("Parcel booked! Give this Tracking ID to the customer :",tracking_id)

    elif choice=="2":
        tracking_id=get_tracking_id(parcels)
        if tracking_id!="":
            show_parcel(tracking_id,parcels[tracking_id])

    elif choice=="3":
        tracking_id=get_tracking_id(parcels)
        if tracking_id!="":
            parcel=parcels[tracking_id]
            step=STATUSES.index(parcel["status"])
            if step==len(STATUSES)-1:
                print("This parcel is already Delivered.")
            else:
                parcel["status"]=STATUSES[step+1]
                print(tracking_id,"is now :",parcel["status"])

    elif choice=="4":
        print()
        print("ID".ljust(10)+"Receiver".ljust(12)+"City".ljust(14)+"Status")
        delivered=0
        for tracking_id in parcels:
            parcel=parcels[tracking_id]
            print(tracking_id.ljust(10)+parcel["receiver"].ljust(12)+parcel["city"].ljust(14)+parcel["status"])
            if parcel["status"]=="Delivered":
                delivered=delivered+1
        print("Total parcels :",len(parcels),"  Delivered :",delivered,"  Pending :",len(parcels)-delivered)

    elif choice=="5":
        print("Closing the tracker. Goodbye!")
        break

    else:
        print("Please choose a number from 1 to 5.")
