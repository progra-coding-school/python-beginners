def get_km(message):
    while True:
        text=input(message)
        if text.isdigit() and int(text)<=100:
            return int(text)
        print("Please type a whole number from 0 to 100.")

def route_distance(start,stop_list):
    total=0
    current=start
    for stop in stop_list:
        total=total+abs(stop[1]-current)
        current=stop[1]
    return total


print("=== Delivery Route Planner ===")
print("FreshMart Grocery Van, NH 44 Highway")
print("All shops are on one straight highway. The warehouse is at KM 0.")
print()

count=input("How many shops to deliver to today (2 to 8)? ")
while count not in ["2","3","4","5","6","7","8"]:
    count=input("Please type a number from 2 to 8 : ")
count=int(count)

stops=[]
for number in range(1,count+1):
    name=input("Shop "+str(number)+" name : ").strip()
    if name=="":
        name="Shop "+str(number)
    km=get_km("  KM marker of "+name+" : ")
    stops.append([name,km])

typed_distance=route_distance(0,stops)

remaining=stops.copy()
planned=[]
current=0
while len(remaining)>0:
    nearest=remaining[0]
    for stop in remaining:
        if abs(stop[1]-current)<abs(nearest[1]-current):
            nearest=stop
    planned.append(nearest)
    remaining.remove(nearest)
    current=nearest[1]

planned_distance=route_distance(0,planned)

print()
print("===== PLANNED ROUTE (nearest shop next) =====")
current=0
print("Start at Warehouse (KM 0)")
for stop in planned:
    print("  -> drive",abs(stop[1]-current),"km to",stop[0],"(KM",str(stop[1])+")")
    current=stop[1]
print()
print("Distance in the order you typed :",typed_distance,"km")
print("Distance with the planned route :",planned_distance,"km")
if planned_distance<typed_distance:
    saved=typed_distance-planned_distance
    print("You save",saved,"km! At Rs. 12 per km of diesel, that is Rs.",saved*12)
else:
    print("Your order was already a good route!")
