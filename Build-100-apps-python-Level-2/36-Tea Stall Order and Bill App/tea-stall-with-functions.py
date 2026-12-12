
# Tea Stall Order & Bill App Using Functions

# Settings (constants)
GST_PERCENT = 5
MAX_QUANTITY = 20
NOTES = [500, 200, 100, 50, 20, 10, 5, 2, 1]


def get_menu():

    # Item code -> details
    menu = {
        1: {"name": "Tea", "price": 15},
        2: {"name": "Coffee", "price": 20},
        3: {"name": "Samosa", "price": 15},
        4: {"name": "Vada", "price": 10},
        5: {"name": "Bun Butter", "price": 25},
        6: {"name": "Biscuit Packet", "price": 10}
    }
    return menu


def ask_new_customer():
    while True:
        more = input("\nNew customer? (y/n): ").strip().lower()
        if more == "y" or more == "n":
            return more == "y"
        print("Please type y or n.")


def show_menu(menu):
    print("\nMENU")
    for code in menu:
        print("  ", code, "-", menu[code]["name"], "- Rs.", menu[code]["price"])


def take_order(menu):

    # Returns a dictionary: item code -> quantity
    order = {}
    while True:
        try:
            code = int(input("Item code (0 = done): "))
        except ValueError:
            print("Please enter a number.")
            continue

        if code == 0:
            return order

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

        add_to_count(order, code, quantity)


def add_to_count(counts, code, quantity):

    # Used for one customer's order AND for the whole day's sales
    if code in counts:
        counts[code] = counts[code] + quantity
    else:
        counts[code] = quantity


def print_bill(menu, customer, order):

    # Returns the total (rounded to the nearest rupee)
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
    return total


def get_cash(total):
    while True:
        try:
            cash = int(input("Cash given: Rs."))
            if cash >= total:
                return cash
            print("Not enough! The total is Rs.", total)
        except ValueError:
            print("Please enter a whole number.")


def show_change(change):

    # Give the change with the fewest notes and coins
    print("Change: Rs.", change)
    remaining = change
    for note in NOTES:
        count = remaining // note
        if count > 0:
            print("   Rs.", note, "x", count)
        remaining = remaining % note


def find_best_seller(items_sold):
    best_code = 0
    best_quantity = 0
    for code in items_sold:
        if items_sold[code] > best_quantity:
            best_quantity = items_sold[code]
            best_code = code
    return best_code, best_quantity


def display_summary(menu, customers_served, total_sales, items_sold,
                    biggest_bill, biggest_customer):
    print("\n----- END OF THE DAY SUMMARY -----")

    if customers_served == 0:
        print("No customers today.")
        return

    print("Customers Served:", customers_served)
    print("Total Sales: Rs.", total_sales)

    print("\nItems Sold:")
    for code in items_sold:
        print("  ", menu[code]["name"], ":", items_sold[code])

    best_code, best_quantity = find_best_seller(items_sold)
    print("\nBest-Selling Item:", menu[best_code]["name"], "(", best_quantity, "sold )")
    print("Biggest Bill: Rs.", biggest_bill, "by", biggest_customer)


# Main Program

menu = get_menu()

items_sold = {}
customers_served = 0
total_sales = 0
biggest_bill = 0
biggest_customer = ""

print("----- MURUGAN ANNA'S TEA STALL -----")

while ask_new_customer():

    customer = input("Customer name: ").strip()

    show_menu(menu)

    order = take_order(menu)

    if len(order) == 0:
        print("No order taken.")
        continue

    total = print_bill(menu, customer, order)

    cash = get_cash(total)

    show_change(cash - total)

    print("Thank you,", customer + "! Visit again.")

    # Update the day totals
    customers_served = customers_served + 1
    total_sales = total_sales + total

    for code in order:
        add_to_count(items_sold, code, order[code])

    if total > biggest_bill:
        biggest_bill = total
        biggest_customer = customer

display_summary(menu, customers_served, total_sales, items_sold,
                biggest_bill, biggest_customer)
