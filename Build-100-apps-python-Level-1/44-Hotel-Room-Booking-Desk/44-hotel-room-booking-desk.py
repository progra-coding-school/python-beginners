def show_rooms(rooms):
    print()
    print("Room map  ( -- = free )")
    for floor in range(FLOORS,0,-1):
        line="Floor "+str(floor)+" : "
        for room in range(1,ROOMS_PER_FLOOR+1):
            room_number=floor*100+room
            guest=rooms[floor-1][room-1]
            if guest=="":
                line=line+str(room_number)+"[--]  "
            else:
                line=line+str(room_number)+"["+guest[:2].upper()+"]  "
        print(line)

def get_room():
    text=input("Room number (like 101 or 304) : ")
    if text.isdigit():
        number=int(text)
        floor=number//100
        room=number%100
        if 1<=floor<=FLOORS and 1<=room<=ROOMS_PER_FLOOR:
            return [floor-1,room-1]
    print("There is no such room in this hotel.")
    return []

def count_free(rooms):
    free=0
    for floor in rooms:
        for guest in floor:
            if guest=="":
                free=free+1
    return free


FLOORS=3
ROOMS_PER_FLOOR=4
RATE_PER_NIGHT=2500

rooms=[]
for floor in range(FLOORS):
    rooms.append([""]*ROOMS_PER_FLOOR)

rooms[0][1]="Gupta"
rooms[2][3]="Sharma"

print("=== Hotel Room Booking Desk ===")
print("Hotel Sea Breeze, Puducherry")

while True:
    print()
    print("1. Show room map")
    print("2. Check in a guest")
    print("3. Check out a guest")
    print("4. Find a guest")
    print("5. Exit")
    choice=input("Choose 1 to 5 : ")

    if choice=="1":
        show_rooms(rooms)
        total=FLOORS*ROOMS_PER_FLOOR
        free=count_free(rooms)
        print("Free rooms :",free,"of",total)

    elif choice=="2":
        if count_free(rooms)==0:
            print("Sorry! The hotel is FULL.")
            continue
        show_rooms(rooms)
        place=get_room()
        if place!=[]:
            floor=place[0]
            room=place[1]
            if rooms[floor][room]!="":
                print("That room is already taken by",rooms[floor][room])
            else:
                guest=input("Guest name : ").strip()
                if guest=="":
                    print("Guest name cannot be empty.")
                else:
                    rooms[floor][room]=guest
                    print("Welcome,",guest+"! Room",(floor+1)*100+room+1,"is yours.")

    elif choice=="3":
        place=get_room()
        if place!=[]:
            floor=place[0]
            room=place[1]
            if rooms[floor][room]=="":
                print("That room is already empty.")
            else:
                nights=input("How many nights did they stay? ")
                while not nights.isdigit() or int(nights)==0:
                    nights=input("Please type a whole number bigger than 0 : ")
                bill=int(nights)*RATE_PER_NIGHT
                print("Bill for",rooms[floor][room],": Rs.",bill)
                print("Thank you for staying with us!")
                rooms[floor][room]=""

    elif choice=="4":
        search=input("Guest name : ").strip().lower()
        found=False
        for floor in range(FLOORS):
            for room in range(ROOMS_PER_FLOOR):
                if search!="" and rooms[floor][room].lower()==search:
                    print(rooms[floor][room],"is in room",(floor+1)*100+room+1)
                    found=True
        if found==False:
            print("No guest with that name.")

    elif choice=="5":
        print("Closing the front desk. Goodbye!")
        break

    else:
        print("Please choose a number from 1 to 5.")
