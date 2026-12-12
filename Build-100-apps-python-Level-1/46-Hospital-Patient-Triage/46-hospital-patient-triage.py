def get_level():
    print("  1 = CRITICAL (chest pain, breathing problem, heavy bleeding)")
    print("  2 = SERIOUS  (high fever, broken bone, deep cut)")
    print("  3 = NORMAL   (cold, cough, small injury)")
    while True:
        level=input("  Level (1, 2 or 3) : ")
        if level in ["1","2","3"]:
            return int(level)
        print("  Please type 1, 2 or 3.")

def find_next(patients):
    next_patient=patients[0]
    for patient in patients:
        if patient["level"]<next_patient["level"]:
            next_patient=patient
    return next_patient

def show_waiting(patients):
    if len(patients)==0:
        print("No patients waiting.")
        return
    print("Waiting list (in the order the doctor will see them):")
    position=1
    for level in [1,2,3]:
        for patient in patients:
            if patient["level"]==level:
                print(" ",position,".",patient["name"].ljust(12),LEVEL_NAMES[level],"-",patient["problem"])
                position=position+1


LEVEL_NAMES={1:"CRITICAL",2:"SERIOUS ",3:"NORMAL  "}

patients=[]
seen=0

print("=== Hospital Patient Triage ===")
print("City Care Hospital, Emergency Ward, Bengaluru")
print("Sickest patient first, not first come first served!")

while True:
    print()
    print("1. Register a patient (nurse)")
    print("2. Call next patient (doctor)")
    print("3. Show waiting list")
    print("4. End shift")
    choice=input("Choose 1 to 4 : ")

    if choice=="1":
        name=input("Patient name : ").strip()
        problem=input("Problem : ").strip()
        if name=="" or problem=="":
            print("Name and problem cannot be empty.")
        else:
            level=get_level()
            patients.append({"name":name,"problem":problem,"level":level})
            print(name,"registered as",LEVEL_NAMES[level].strip())
            if level==1:
                print("!!! CRITICAL patient. Doctor, please come at once !!!")

    elif choice=="2":
        if len(patients)==0:
            print("No patients waiting.")
        else:
            patient=find_next(patients)
            patients.remove(patient)
            seen=seen+1
            print("Doctor, please see :",patient["name"],"-",patient["problem"],"(",LEVEL_NAMES[patient["level"]].strip(),")")
            print("Still waiting :",len(patients))

    elif choice=="3":
        show_waiting(patients)

    elif choice=="4":
        print("Patients seen this shift :",seen)
        print("Patients handed over to the next shift :",len(patients))
        print("Shift ended. Goodbye!")
        break

    else:
        print("Please choose a number from 1 to 4.")
