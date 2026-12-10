print("=== Weekly Screen Time Tracker ===")

name=input("Enter your name : ")

days=["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"]
minutes=[]

print()
print("Enter your screen time (TV + mobile + games) for each day, in minutes.")

for day in days:
    time=input(day+" : ")
    time=int(time)
    if time<0:
        print("Screen time cannot be less than 0. Counting it as 0.")
        time=0
    minutes.append(time)

total=0
highest=minutes[0]
highest_day=days[0]
lowest=minutes[0]
lowest_day=days[0]

for index in range(7):
    total=total+minutes[index]
    if minutes[index]>highest:
        highest=minutes[index]
        highest_day=days[index]
    if minutes[index]<lowest:
        lowest=minutes[index]
        lowest_day=days[index]

average=total//7
hours=total//60
extra_minutes=total%60

print()
print("--- Screen Time Report for",name,"---")
for index in range(7):
    print(days[index],":",minutes[index],"minutes")
print()
print("Total this week   :",total,"minutes (",hours,"hours and",extra_minutes,"minutes )")
print("Average per day   :",average,"minutes")
print("Most screen time  :",highest_day,"(",highest,"minutes )")
print("Least screen time :",lowest_day,"(",lowest,"minutes )")
print()

if average<=60:
    print("Great job,",name+"! Your screen time is healthy.")
elif average<=120:
    print(name+", try to cut down a little. Read a book or play outside!")
else:
    print("Too much screen time,",name+"! Time to go out and play!")
