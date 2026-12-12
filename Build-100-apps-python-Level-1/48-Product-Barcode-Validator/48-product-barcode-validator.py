def find_check_digit(first_twelve):
    total=0
    for position in range(12):
        digit=int(first_twelve[position])
        if position%2==0:
            total=total+digit*1
        else:
            total=total+digit*3
    return (10-total%10)%10

def show_working(first_twelve):
    line=""
    total=0
    for position in range(12):
        digit=int(first_twelve[position])
        if position%2==0:
            weight=1
        else:
            weight=3
        total=total+digit*weight
        line=line+first_twelve[position]+"x"+str(weight)+" "
    print("  Working :",line)
    print("  Total   :",total)
    print("  Last digit of total :",total%10)
    print("  Check digit = 10 -",total%10,"=",10-total%10,"(if it is 10, use 0) ->",find_check_digit(first_twelve))

def get_digits(message,length):
    while True:
        code=input(message).strip().replace(" ","")
        if code.isdigit() and len(code)==length:
            return code
        print("Please type exactly",length,"digits (numbers only).")


print("=== Product Barcode Validator ===")
print("SuperSave Supermarket Billing Counter")
print("Checks 13-digit barcodes (EAN-13), like the ones on biscuit packets.")

scanned=0
good=0

while True:
    print()
    print("1. Check a barcode")
    print("2. Make the check digit for a new product (12 digits)")
    print("3. Exit")
    choice=input("Choose 1 to 3 : ")

    if choice=="1":
        code=get_digits("Type the 13-digit barcode : ",13)
        scanned=scanned+1
        first_twelve=code[:12]
        last_digit=int(code[12])
        correct=find_check_digit(first_twelve)
        show_working(first_twelve)
        if last_digit==correct:
            good=good+1
            print("VALID barcode. Beep! Item added to the bill.")
            if code[:3]=="890":
                print("This product's code starts with 890: it was registered in INDIA.")
        else:
            print("INVALID barcode! Last digit is",last_digit,"but should be",correct)
            print("Maybe a digit was typed wrong or the label is damaged. Please type it again.")

    elif choice=="2":
        first_twelve=get_digits("Type the first 12 digits : ",12)
        show_working(first_twelve)
        print("Full barcode to print on the packet :",first_twelve+str(find_check_digit(first_twelve)))

    elif choice=="3":
        print("Barcodes checked :",scanned,"  Valid :",good,"  Invalid :",scanned-good)
        print("Goodbye!")
        break

    else:
        print("Please choose a number from 1 to 3.")
