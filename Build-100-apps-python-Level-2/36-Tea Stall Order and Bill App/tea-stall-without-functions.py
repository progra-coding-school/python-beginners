
# Tea Stall Order & Bill App

# Settings (constants)
GST_PERCENT = 5
MAX_QUANTITY = 20
NOTES = [500, 200, 100, 50, 20, 10, 5, 2, 1]

# Item code -> details
menu = {
    1: {"name": "Tea", "price": 15},
    2: {"name": "Coffee", "price": 20},
    3: {"name": "Samosa", "price": 15},
    4: {"name": "Vada", "price": 10},
    5: {"name": "Bun Butter", "price": 25},
    6: {"name": "Biscuit Packet", "price": 10}
}

# Day totals
items_sold = {}          # item code -> quantity sold today
customers_served = 0
total_sales = 0
biggest_bill = 0
biggest_customer = ""

print("----- MURUGAN ANNA'S TEA STALL -----")

while True:

    more = input("\nNew customer? (y/n): ").strip().lower()

    if more == "n":
        break
    if more != "y":
        print("Please type y or n.")
        continue

    customer = input("Customer name: ").strip()

    # Show the menu
    print("\nMENU")
    for code in menu:
        print("  ", code, "-", menu[code]["name"], "- Rs.", menu[code]["price"])

    # Take the order
    order = {}
    while True:
        try:
            code = int(input("Item code (0 = done): "))
        except ValueError:
            print("Please enter a number.")
            continue

        if code == 0:
            break

        if code not in menu:
            print("No item with code", code)
            continue

        try:
            quantity = int(input("Quantity of " + menu[code]["name"] + ": "))
        except ValueError:
            print("Please enter a number.")
            continue

        if quantity < 1 or quantity > MAX_QUANTITY:
            print("Quantity must be 1 to 20.")
            continue

        if code in order:
            order[code] = order[code] + quantity
        else:
            order[code] = quantity

    if len(order) == 0:
        print("No order taken.")
        continue

    # Bill
    print("\n----- BILL -----")
    print("Customer:", customer)

    subtotal = 0
    for code in order:
        amount = menu[code]["price"] * order[code]
        subtotal = subtotal + amount
        print(menu[code]["name"], "x", order[code], "= Rs.", amount)

    gst = subtotal * GST_PERCENT / 100
    # Round to the nearest rupee (0.5 goes UP, like shops do)
    total = int(subtotal + gst + 0.5)

    print("Subtotal: Rs.", subtotal)
    print("GST (5%): Rs.", gst)
    print("Total: Rs.", total)

    # Payment
    while True:
        try:
            cash = int(input("Cash given: Rs."))
            if cash >= total:
                break
            print("Not enough! The total is Rs.", total)
        except ValueError:
            print("Please enter a whole number.")

    change = cash - total
    print("Change: Rs.", change)

    # Give the change with the fewest notes and coins
    remaining = change
    for note in NOTES:
        count = remaining // note
        if count > 0:
            print("   Rs.", note, "x", count)
        remaining = remaining % note

    print("Thank you,", customer + "! Visit again.")

    # Update the day totals
    customers_served = customers_served + 1
    total_sales = total_sales + total

    for code in order:
        if code in items_sold:
            items_sold[code] = items_sold[code] + order[code]
        else:
            items_sold[code] = order[code]

    if total > biggest_bill:
        biggest_bill = total
        biggest_customer = customer


# End of the day summary
print("\n----- END OF THE DAY SUMMARY -----")

if customers_served == 0:
    print("No customers today.")
else:
    print("Customers Served:", customers_served)
    print("Total Sales: Rs.", total_sales)

    print("\nItems Sold:")
    best_code = 0
    best_quantity = 0
    for code in items_sold:
        print("  ", menu[code]["name"], ":", items_sold[code])
        if items_sold[code] > best_quantity:
            best_quantity = items_sold[code]
            best_code = code

    print("\nBest-Selling Item:", menu[best_code]["name"], "(", best_quantity, "sold )")
    print("Biggest Bill: Rs.", biggest_bill, "by", biggest_customer)
