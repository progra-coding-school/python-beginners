
# Clinic Token Queue Using Functions

# Settings (constants)
MAX_TOKENS = 20
SENIOR_AGE = 60
CONSULT_MINUTES = 10
PRIORITY = {"Emergency": 1, "Senior": 2, "Normal": 3}   # Smaller number goes first


def show_menu(waiting, tokens_left):
    print("\n=== MENU ===  (Waiting:", waiting, "| Tokens left:", tokens_left, ")")
    print("1. New patient")
    print("2. Call next patient")
    print("3. Show the queue")
    print("4. Check my token")
    print("5. Close the clinic")
    return input("Choose 1-5: ").strip()


def get_whole_number(question):

    # Returns a whole number, or None if it is not one
    try:
        return int(input(question))
    except ValueError:
        print("Please enter a whole number.")
        return None


def get_patient_type(age):

    # Returns "Emergency", "Senior" or "Normal", or "" if the answer is wrong
    emergency = input("Emergency? (Y / N): ").strip().upper()
    if emergency == "Y":
        return "Emergency"
    if emergency == "N":
        if age >= SENIOR_AGE:
            return "Senior"
        return "Normal"
    print("Please type Y or N.")
    return ""


def find_position(queue, kind):

    # Before the first patient with a LOWER priority, else at the back
    for i in range(len(queue)):
        if PRIORITY[queue[i]["type"]] > PRIORITY[kind]:
            return i
    return len(queue)


def add_patient(queue, next_token):

    # Returns the next token number (the same one if no patient was added)
    if next_token > MAX_TOKENS:
        print("Sorry, today's tokens are over. Please come tomorrow.")
        return next_token

    name = input("Patient name: ").strip().title()
    if name == "":
        print("Name cannot be empty.")
        return next_token

    age = get_whole_number("Age: ")
    if age is None:
        return next_token
    if age < 1 or age > 120:
        print("Age must be from 1 to 120.")
        return next_token

    kind = get_patient_type(age)
    if kind == "":
        return next_token

    patient = {"token": next_token, "name": name, "age": age, "type": kind}
    position = find_position(queue, kind)
    queue.insert(position, patient)

    print("\n--- TOKEN ---")
    print("Token   :", patient["token"])
    print("Name    :", name, "(" + kind + ")")
    print("Position:", position + 1, "| Waiting time:", position * CONSULT_MINUTES, "minutes")
    return next_token + 1


def call_next(queue, seen):
    if len(queue) == 0:
        print("No patients waiting.")
        return
    patient = queue.pop(0)
    seen.append(patient)
    print("\n📢 Token", patient["token"], "-", patient["name"] + ", please go to the doctor's room.")


def show_queue(queue):
    if len(queue) == 0:
        print("No patients waiting.")
        return
    print("\n========== WAITING QUEUE ==========")
    print("Pos  Token  Name".ljust(28), "Age  Type".ljust(16), "Wait")
    for i in range(len(queue)):
        patient = queue[i]
        print(str(i + 1).rjust(3), str(patient["token"]).rjust(6), " " + patient["name"].ljust(16),
              str(patient["age"]).rjust(3), " " + patient["type"].ljust(11),
              str(i * CONSULT_MINUTES).rjust(3), "min")


def check_token(queue, seen):
    token = get_whole_number("Your token number: ")
    if token is None:
        return

    for i in range(len(queue)):
        if queue[i]["token"] == token:
            print("Token", token, "-", queue[i]["name"] + ": position", i + 1,
                  "| Waiting time:", i * CONSULT_MINUTES, "minutes")
            return

    for patient in seen:
        if patient["token"] == token:
            print("Token", token, "-", patient["name"] + ": Already seen by the doctor.")
            return

    print("No such token.")


def count_types(seen):

    # Returns a dictionary: type -> how many were seen
    counts = {"Emergency": 0, "Senior": 0, "Normal": 0}
    for patient in seen:
        counts[patient["type"]] = counts[patient["type"]] + 1
    return counts


def show_summary(tokens_given, queue, seen):
    counts = count_types(seen)
    print("\n========== DAY SUMMARY ==========")
    print("Tokens Given     :", tokens_given)
    print("Patients Seen    :", len(seen))
    print("  Emergency      :", counts["Emergency"])
    print("  Senior         :", counts["Senior"])
    print("  Normal         :", counts["Normal"])
    print("Still Waiting    :", len(queue))
    for patient in queue:
        print("   Token", patient["token"], "-", patient["name"])
    print("Clinic closed. Take care, everyone!")


# Main Program

print("----- DR. MEENA'S CLINIC - TOKEN MACHINE -----")

queue = []        # Patients waiting (position 0 goes next)
seen = []         # Patients who met the doctor
next_token = 1

while True:
    choice = show_menu(len(queue), MAX_TOKENS - next_token + 1)

    if choice == "1":
        next_token = add_patient(queue, next_token)
    elif choice == "2":
        call_next(queue, seen)
    elif choice == "3":
        show_queue(queue)
    elif choice == "4":
        check_token(queue, seen)
    elif choice == "5":
        show_summary(next_token - 1, queue, seen)
        break
    else:
        print("Please choose 1 to 5.")
