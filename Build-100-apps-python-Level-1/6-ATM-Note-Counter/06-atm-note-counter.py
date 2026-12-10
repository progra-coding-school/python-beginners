print("=== ATM Note Counter ===")

amount=input("Enter the amount to withdraw (Rs.) : ")
amount=int(amount)

if amount<=0:
    print("Invalid amount! Please enter an amount more than 0.")
elif amount%10!=0:
    print("Sorry! This ATM only gives amounts in multiples of 10.")
else:
    remaining=amount

    notes500=remaining//500
    remaining=remaining%500

    notes200=remaining//200
    remaining=remaining%200

    notes100=remaining//100
    remaining=remaining%100

    notes50=remaining//50
    remaining=remaining%50

    notes20=remaining//20
    remaining=remaining%20

    notes10=remaining//10
    remaining=remaining%10

    total_notes=notes500+notes200+notes100+notes50+notes20+notes10

    print()
    print("--- Your Notes for Rs.",amount,"---")
    print("Rs. 500 x",notes500)
    print("Rs. 200 x",notes200)
    print("Rs. 100 x",notes100)
    print("Rs.  50 x",notes50)
    print("Rs.  20 x",notes20)
    print("Rs.  10 x",notes10)
    print("Total number of notes :",total_notes)
