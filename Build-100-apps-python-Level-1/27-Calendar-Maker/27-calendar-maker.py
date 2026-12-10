print("=== Calendar Maker ===")

month_names=["January","February","March","April","May","June","July",
             "August","September","October","November","December"]
days_in_month=[31,28,31,30,31,30,31,31,30,31,30,31]

month=input("Enter the month number (1-12) : ")
month=int(month)
year=input("Enter the year : ")
year=int(year)
start_day=input("Which day is the 1st of the month? (1=Mon, 2=Tue ... 7=Sun) : ")
start_day=int(start_day)
special=input("Enter a special date to mark with * (or 0 for none) : ")
special=int(special)

if month<1 or month>12:
    print("Invalid month! Please enter a number from 1 to 12.")
elif year<=0:
    print("Invalid year!")
elif start_day<1 or start_day>7:
    print("Invalid day! Please enter a number from 1 to 7.")
else:
    total_days=days_in_month[month-1]
    if month==2 and ((year%4==0 and year%100!=0) or year%400==0):
        total_days=29

    print()
    print("      ",month_names[month-1],year)
    print(" Mo  Tu  We  Th  Fr  Sa  Su")

    print("    "*(start_day-1),end="")

    sundays=0
    for day in range(1,total_days+1):
        if day==special:
            print(str(day).rjust(3)+"*",end="")
        else:
            print(str(day).rjust(3)+" ",end="")

        position=(start_day-1+day)%7
        if position==0:
            sundays=sundays+1
            print()

    print()
    print()
    print("Days in this month :",total_days)
    print("Number of Sundays  :",sundays)
    if special>=1 and special<=total_days:
        print("Your special date",special,"is marked with *")
    elif special!=0:
        print("Your special date",special,"is not in this month!")
