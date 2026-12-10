print("=== Shape Calculator ===")

choice=""

while choice!="4":
    print()
    print("--- Menu ---")
    print("1. Square    (area and perimeter)")
    print("2. Rectangle (area and perimeter)")
    print("3. Triangle  (perimeter)")
    print("4. Exit")
    choice=input("Enter your choice (1-4) : ")

    if choice=="1":
        side=input("Enter the side of the square (cm) : ")
        side=int(side)
        area=side*side
        perimeter=4*side
        print("Area of the square      :",area,"sq. cm")
        print("Perimeter of the square :",perimeter,"cm")
    elif choice=="2":
        length=input("Enter the length of the rectangle (cm) : ")
        length=int(length)
        breadth=input("Enter the breadth of the rectangle (cm) : ")
        breadth=int(breadth)
        area=length*breadth
        perimeter=2*(length+breadth)
        print("Area of the rectangle      :",area,"sq. cm")
        print("Perimeter of the rectangle :",perimeter,"cm")
    elif choice=="3":
        side1=input("Enter side 1 of the triangle (cm) : ")
        side1=int(side1)
        side2=input("Enter side 2 of the triangle (cm) : ")
        side2=int(side2)
        side3=input("Enter side 3 of the triangle (cm) : ")
        side3=int(side3)
        perimeter=side1+side2+side3
        print("Perimeter of the triangle :",perimeter,"cm")
    elif choice=="4":
        print("Thank you for using the Shape Calculator. Bye!")
    else:
        print("Invalid choice! Please enter 1, 2, 3 or 4.")
