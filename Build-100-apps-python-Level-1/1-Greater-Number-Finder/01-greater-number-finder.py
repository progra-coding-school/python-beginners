number1=input("Please enter the first number : ")
number1=int(number1)
print("Number 1: ",number1)

number2=input("Please enter the second number : ")
number2=int(number2)
print("Number 2: ",number2)

if number1>number2:
    print("Number 1 is greater",number1)
elif number1==number2:
    print("Both numbers are equal",number1)
else:
    print("Number 2 is greater",number2)