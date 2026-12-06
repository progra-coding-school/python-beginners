
# School Canteen Order

# Show the menu
print("----- SCHOOL CANTEEN MENU -----")
print("1. Idli (2 pcs)  - Rs. 20")
print("2. Dosa          - Rs. 35")
print("3. Samosa        - Rs. 16")
print("4. Lemon Juice   - Rs. 15")

name = input("\nEnter your name: ")
choice = int(input("Enter item number (1-4): "))
quantity = int(input("Enter quantity: "))
money = int(input("Enter money given: Rs."))

# Find the item and price from the menu number
if choice == 1:
    item = "Idli"
    price = 20

elif choice == 2:
    item = "Dosa"
    price = 35

elif choice == 3:
    item = "Samosa"
    price = 16

elif choice == 4:
    item = "Lemon Juice"
    price = 15

else:
    item = "Invalid Choice"
    price = 0

# Calculate the total bill
total = price * quantity

# Check the order and find the change
if price == 0:
    change = money
    status = "Invalid Choice. Money returned."

elif money >= total:
    change = money - total
    status = "Order Placed! Enjoy your food!"

else:
    change = money
    status = "Not enough money! Need Rs. " + str(total - money) + " more."

# Break the change into notes and coins
tens = change // 10
balance = change % 10
fives = balance // 5
ones = balance % 5

print("\n----- CANTEEN RECEIPT -----")
print("Student:", name)
print("Item:", item, "x", quantity)
print("Total Bill: Rs.", total)
print("Money Given: Rs.", money)
print("Change: Rs.", change)
print("Rs.10 notes:", tens, "| Rs.5 coins:", fives, "| Rs.1 coins:", ones)
print("Status:", status)
