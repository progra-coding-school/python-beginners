def get_days(name):
    while True:
        text=input("Days present for "+name+" (0 to "+str(WORKING_DAYS)+") : ")
        if text.isdigit() and int(text)<=WORKING_DAYS:
            return int(text)
        print("Please type a whole number from 0 to",WORKING_DAYS)


WORKING_DAYS=26
FULL_ATTENDANCE_BONUS=1000

employees={"Anitha":800,"Bharath":750,"Chitra":900,"Dinesh":700,"Farhan":850}

print("=== Office Attendance and Payroll ===")
print("Kaveri Textiles Pvt. Ltd., Tiruppur")
print("Working days this month :",WORKING_DAYS)
print("Full attendance bonus   : Rs.",FULL_ATTENDANCE_BONUS)
print()

attendance={}
for name in employees:
    attendance[name]=get_days(name)

total_payroll=0
full_attendance=[]
low_attendance=[]

print()
print("============== SALARY SHEET ==============")
print("Name".ljust(10)+"Days".ljust(6)+"Per day".ljust(9)+"Bonus".ljust(7)+"Salary")
print("------------------------------------------")
for name in employees:
    days=attendance[name]
    daily_wage=employees[name]
    salary=days*daily_wage
    bonus=0
    if days==WORKING_DAYS:
        bonus=FULL_ATTENDANCE_BONUS
        full_attendance.append(name)
    if days<WORKING_DAYS/2:
        low_attendance.append(name)
    salary=salary+bonus
    total_payroll=total_payroll+salary
    print(name.ljust(10)+str(days).ljust(6)+str(daily_wage).ljust(9)+str(bonus).ljust(7)+str(salary))
print("------------------------------------------")
print("Total salary to pay this month : Rs.",total_payroll)
print()

if len(full_attendance)>0:
    print("Full attendance (bonus given) :",", ".join(full_attendance))
if len(low_attendance)>0:
    print("Less than half the days (HR will talk to them) :",", ".join(low_attendance))
