print("=== Number Plate Detective ===")

number=input("Enter the 4-digit number from the number plate : ")
number=int(number)
print("Number: ",number)

if number<=0:
    print("Invalid number! Please enter a number more than 0.")
else:
    remaining=number
    digit_count=0
    digit_sum=0
    reversed_number=0

    while remaining>0:
        last_digit=remaining%10
        digit_count=digit_count+1
        digit_sum=digit_sum+last_digit
        reversed_number=reversed_number*10+last_digit
        remaining=remaining//10

    print()
    print("--- Detective Report ---")
    print("Number of digits :",digit_count)
    print("Sum of digits    :",digit_sum)
    print("Reversed number  :",reversed_number)

    if number==reversed_number:
        print("MIRROR NUMBER! It reads the same both ways!")
    else:
        print("Not a mirror number.")

    if digit_sum%2==0:
        print("The sum is EVEN. Point to Aarav!")
    else:
        print("The sum is ODD. Point to Diya!")
