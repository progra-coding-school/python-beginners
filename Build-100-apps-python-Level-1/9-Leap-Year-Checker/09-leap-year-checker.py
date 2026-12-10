print("=== Leap Year Checker ===")

year=input("Enter a year : ")
year=int(year)
print("Year: ",year)

if year<=0:
    print("Invalid year! Please enter a year more than 0.")
elif (year%4==0 and year%100!=0) or year%400==0:
    print(year,"is a LEAP year. February has 29 days.")
else:
    print(year,"is NOT a leap year. February has 28 days.")
