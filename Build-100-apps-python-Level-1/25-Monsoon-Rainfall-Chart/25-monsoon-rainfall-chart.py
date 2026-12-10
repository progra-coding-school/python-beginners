print("=== Monsoon Rainfall Chart ===")

city=input("Enter the name of your city : ")

months=["June","July","August","September","October","November"]
rainfall=[]

print()
print("Enter the rainfall for each month, in centimetres (cm).")

for month in months:
    rain=input(month+" : ")
    rain=int(rain)
    if rain<0:
        print("Rainfall cannot be less than 0. Counting it as 0.")
        rain=0
    rainfall.append(rain)

total=sum(rainfall)
average=total//len(rainfall)
wettest=max(rainfall)
driest=min(rainfall)
wettest_month=months[rainfall.index(wettest)]
driest_month=months[rainfall.index(driest)]

print()
print("--- Rainfall Chart for",city,"(each # = 1 cm) ---")
for index in range(len(months)):
    print(months[index].ljust(10),"|","#"*rainfall[index],rainfall[index])
print()

months_above_average=0
for rain in rainfall:
    if rain>average:
        months_above_average=months_above_average+1

print("Total rainfall       :",total,"cm")
print("Average per month    :",average,"cm")
print("Wettest month        :",wettest_month,"(",wettest,"cm )")
print("Driest month         :",driest_month,"(",driest,"cm )")
print("Months above average :",months_above_average)
print()

if wettest_month=="October" or wettest_month=="November":
    print(city,"gets most of its rain from the NORTH-EAST monsoon.")
elif wettest_month=="June" or wettest_month=="July" or wettest_month=="August" or wettest_month=="September":
    print(city,"gets most of its rain from the SOUTH-WEST monsoon.")
