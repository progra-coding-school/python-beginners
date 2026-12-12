def get_number(message,lowest,highest):
    while True:
        text=input(message)
        if text.isdigit() and lowest<=int(text)<=highest:
            return int(text)
        print("Please type a whole number from",lowest,"to",highest)

def get_yes_no(message):
    while True:
        answer=input(message).strip().lower()
        if answer in ["y","n"]:
            return answer
        print("Please type y or n.")


MIN_WEIGHT=495
MAX_WEIGHT=505
TARGET_PERCENT=90

print("=== Factory Quality Checker ===")
print("Neer Pure Water Bottling Plant, Hosur")
print("A good bottle weighs",MIN_WEIGHT,"to",MAX_WEIGHT,"grams and has its cap sealed.")
print()

total=get_number("How many bottles in this batch? ",1,50)

passed=0
underweight=0
overweight=0
cap_open=0
failed_bottles=[]

for number in range(1,total+1):
    print()
    print("Bottle",number)
    weight=get_number("  Weight in grams : ",0,1000)
    sealed=get_yes_no("  Cap sealed? (y/n) : ")

    problems=[]
    if weight<MIN_WEIGHT:
        problems.append("underweight")
        underweight=underweight+1
    elif weight>MAX_WEIGHT:
        problems.append("overweight")
        overweight=overweight+1
    if sealed=="n":
        problems.append("cap open")
        cap_open=cap_open+1

    if len(problems)==0:
        print("  PASS")
        passed=passed+1
    else:
        print("  FAIL :",", ".join(problems))
        failed_bottles.append(number)

failed=total-passed
pass_percent=passed*100/total

print()
print("====== BATCH REPORT ======")
print("Bottles checked :",total)
print("Passed          :",passed)
print("Failed          :",failed)
print("  Underweight   :",underweight)
print("  Overweight    :",overweight)
print("  Cap open      :",cap_open)
if failed>0:
    print("Failed bottle numbers :",failed_bottles)
print("Pass percentage :",round(pass_percent,1),"%")
print()
if pass_percent>=TARGET_PERCENT:
    print("GOOD BATCH! Send it to the packing section.")
else:
    print("ALERT! Pass percentage is below",TARGET_PERCENT,"%. Stop the machine and call the engineer.")
