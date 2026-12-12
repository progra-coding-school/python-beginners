import math

def get_number(question):
    while True:
        text=input(question)
        try:
            number=float(text)
            if math.isfinite(number):
                return number
            print("Please type a normal number, not '"+text+"'.")
        except ValueError:
            print("Oops! '"+text+"' is not a number. Please try again.")

def tidy(number):
    if math.isfinite(number)==False:
        return number
    if number==int(number):
        return int(number)
    else:
        return round(number,3)


print("=== Crash-Proof Calculator ===")
print("Try to break me! Type letters, divide by 0... I won't crash!")

choice=""

while choice!="q":
    print()
    print("Operations:  +  -  x  /  //  %     (q to quit)")
    choice=input("Choose an operation : ")
    choice=choice.strip().lower()

    if choice=="q":
        print("Bye! I did not crash even once!")
    elif choice not in ["+","-","x","/","//","%"]:
        print("Invalid operation! Please choose one from the list.")
    else:
        number1=get_number("Enter the first number : ")
        number2=get_number("Enter the second number : ")

        try:
            if choice=="+":
                answer=number1+number2
            elif choice=="-":
                answer=number1-number2
            elif choice=="x":
                answer=number1*number2
            elif choice=="/":
                answer=number1/number2
            elif choice=="//":
                answer=number1//number2
            else:
                answer=number1%number2
            print("Answer:",tidy(number1),choice,tidy(number2),"=",tidy(answer))
        except ZeroDivisionError:
            print("Error! You cannot divide by 0. Nobody can, not even a computer!")
