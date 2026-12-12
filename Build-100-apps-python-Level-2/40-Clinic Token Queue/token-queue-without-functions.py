
# Clinic Token Queue

# Settings (constants)
MAX_TOKENS = 20
SENIOR_AGE = 60
CONSULT_MINUTES = 10
PRIORITY = {"Emergency": 1, "Senior": 2, "Normal": 3}   # Smaller number goes first

queue = []        # Patients waiting (position 0 goes next)
seen = []         # Patients who met the doctor
next_token = 1

print("----- DR. MEENA'S CLINIC - TOKEN MACHINE -----")

while True:
    print("\n=== MENU ===  (Waiting:", len(queue), "| Tokens left:", MAX_TOKENS - next_token + 1, ")")
    print("1. New patient")
    print("2. Call next patient")
    print("3. Show the queue")
    print("4. Check my token")
    print("5. Close the clinic")
    choice = input("Choose 1-5: ").strip()

    if choice == "1":
        # New patient
        if next_token > MAX_TOKENS:
            print("Sorry, today's tokens are over. Please come tomorrow.")
            continue

        name = input("Patient name: ").strip().title()
        if name == "":
            print("Name cannot be empty.")
            continue

        try:
            age = int(input("Age: "))
        except ValueError:
            print("Please enter a whole number.")
            continue
        if age < 1 or age > 120:
            print("Age must be from 1 to 120.")
            continue

        emergency = input("Emergency? (Y / N): ").strip().upper()
        if emergency == "Y":
            kind = "Emergency"
        elif emergency == "N":
            if age >= SENIOR_AGE:
                kind = "Senior"
            else:
                kind = "Normal"
        else:
            print("Please type Y or N.")
            continue

        patient = {"token": next_token, "name": name, "age": age, "type": kind}

        # Find the place: before the first patient with a LOWER priority
        position = len(queue)
        for i in range(len(queue)):
            if PRIORITY[queue[i]["type"]] > PRIORITY[kind]:
                position = i
                break
        queue.insert(position, patient)
        next_token = next_token + 1

        print("\n--- TOKEN ---")
        print("Token   :", patient["token"])
        print("Name    :", name, "(" + kind + ")")
        print("Position:", position + 1, "| Waiting time:", position * CONSULT_MINUTES, "minutes")

    elif choice == "2":
        # Call next patient
        if len(queue) == 0:
            print("No patients waiting.")
            continue
        patient = queue.pop(0)
        seen.append(patient)
        print("\n📢 Token", patient["token"], "-", patient["name"] + ", please go to the doctor's room.")

    elif choice == "3":
        # Show the queue
        if len(queue) == 0:
            print("No patients waiting.")
            continue
        print("\n========== WAITING QUEUE ==========")
        print("Pos  Token  Name".ljust(28), "Age  Type".ljust(16), "Wait")
        for i in range(len(queue)):
            patient = queue[i]
            print(str(i + 1).rjust(3), str(patient["token"]).rjust(6), " " + patient["name"].ljust(16),
                  str(patient["age"]).rjust(3), " " + patient["type"].ljust(11),
                  str(i * CONSULT_MINUTES).rjust(3), "min")

    elif choice == "4":
        # Check my token
        try:
            token = int(input("Your token number: "))
        except ValueError:
            print("Please enter a whole number.")
            continue

        found = False
        for i in range(len(queue)):
            if queue[i]["token"] == token:
                print("Token", token, "-", queue[i]["name"] + ": position", i + 1,
                      "| Waiting time:", i * CONSULT_MINUTES, "minutes")
                found = True

        if found == False:
            for patient in seen:
                if patient["token"] == token:
                    print("Token", token, "-", patient["name"] + ": Already seen by the doctor.")
                    found = True

        if found == False:
            print("No such token.")

    elif choice == "5":
        # Close the clinic
        emergency_count = 0
        senior_count = 0
        normal_count = 0
        for patient in seen:
            if patient["type"] == "Emergency":
                emergency_count = emergency_count + 1
            elif patient["type"] == "Senior":
                senior_count = senior_count + 1
            else:
                normal_count = normal_count + 1

        print("\n========== DAY SUMMARY ==========")
        print("Tokens Given     :", next_token - 1)
        print("Patients Seen    :", len(seen))
        print("  Emergency      :", emergency_count)
        print("  Senior         :", senior_count)
        print("  Normal         :", normal_count)
        print("Still Waiting    :", len(queue))
        for patient in queue:
            print("   Token", patient["token"], "-", patient["name"])
        print("Clinic closed. Take care, everyone!")
        break

    else:
        print("Please choose 1 to 5.")
