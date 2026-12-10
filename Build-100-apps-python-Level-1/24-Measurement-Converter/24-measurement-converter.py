def tidy(number):
    if number==int(number):
        return int(number)
    else:
        return round(number,3)

def km_to_m(km):
    return km*1000

def m_to_km(m):
    return m/1000

def kg_to_g(kg):
    return kg*1000

def g_to_kg(g):
    return g/1000

def litres_to_ml(litres):
    return litres*1000

def hours_to_minutes(hours):
    return hours*60

def show_result(value,from_unit,answer,to_unit):
    print("Answer:",tidy(value),from_unit,"=",tidy(answer),to_unit)


print("=== Measurement Converter ===")

choice=""

while choice!="7":
    print()
    print("--- Menu ---")
    print("1. Kilometres to metres")
    print("2. Metres to kilometres")
    print("3. Kilograms to grams")
    print("4. Grams to kilograms")
    print("5. Litres to millilitres")
    print("6. Hours to minutes")
    print("7. Exit")
    choice=input("Enter your choice (1-7) : ")

    if choice in ["1","2","3","4","5","6"]:
        value=input("Enter the value : ")
        value=float(value)

        if value<0:
            print("Measurements cannot be less than 0!")
        elif choice=="1":
            show_result(value,"km",km_to_m(value),"m")
        elif choice=="2":
            show_result(value,"m",m_to_km(value),"km")
        elif choice=="3":
            show_result(value,"kg",kg_to_g(value),"g")
        elif choice=="4":
            show_result(value,"g",g_to_kg(value),"kg")
        elif choice=="5":
            show_result(value,"L",litres_to_ml(value),"mL")
        else:
            show_result(value,"hours",hours_to_minutes(value),"minutes")
    elif choice=="7":
        print("Thank you for using the Measurement Converter. Bye!")
    else:
        print("Invalid choice! Please enter a number from 1 to 7.")
