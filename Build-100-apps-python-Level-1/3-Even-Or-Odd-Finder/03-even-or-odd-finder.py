number=input("Please enter a number : ")
number=int(number)
print("Number: ",number)

remainder=number%2
print("Remainder when divided by 2: ",remainder)

if remainder==0:
    print("The number is even",number)
else:
    print("The number is odd",number)
