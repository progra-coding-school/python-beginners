
# Train Ticket Booking (Chennai to Bengaluru)

name = input("Enter passenger name: ")
age = int(input("Enter passenger age: "))
travel_class = input("Enter travel class (sleeper/3ac/2ac): ")
student = input("Are you a student? (yes/no): ")

# Find the base fare based on the travel class
if travel_class == "sleeper":
    base_fare = 300

elif travel_class == "3ac":
    base_fare = 800

elif travel_class == "2ac":
    base_fare = 1150

else:
    travel_class = "Invalid Class"
    base_fare = 0

# Find the concession based on age OR student
if age < 5:
    concession_type = "Free (Below 5)"
    concession_percent = 100

elif age <= 12:
    concession_type = "Child"
    concession_percent = 50

elif age >= 60 or student == "yes":
    concession_type = "Senior / Student"
    concession_percent = 25

else:
    concession_type = "None"
    concession_percent = 0

# Calculate the concession amount and final fare
concession_amount = base_fare * concession_percent / 100
final_fare = base_fare - concession_amount

print("\n----- TRAIN TICKET -----")
print("Route: Chennai to Bengaluru")
print("Passenger Name:", name)
print("Age:", age)
print("Class:", travel_class)
print("Base Fare: Rs.", base_fare)
print("Concession:", concession_type, "- Rs.", concession_amount)
print("Final Fare: Rs.", final_fare)
