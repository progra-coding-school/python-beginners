
# Diwali Crackers Budget Shop Using Functions

# Settings (constants)
MAX_QUANTITY = 10
DISCOUNT_LIMIT = 500
DISCOUNT_PERCENT = 10


def get_items():

    # Item code -> details (green crackers only)
    items = {
        1: {"name": "Sparklers (box of 10)", "price": 60},
        2: {"name": "Flower Pots (box of 5)", "price": 120},
        3: {"name": "Ground Chakkar (box of 10)", "price": 100},
        4: {"name": "Pencil Crackers (box of 10)", "price": 80},
        5: {"name": "Twinkling Star (box of 10)", "price": 70},
        6: {"name": "Colour Matches (pack)", "price": 30}
    }
    return items


def get_safety_tips():
    return [
        "Always burst crackers with an elder nearby.",
        "Keep a bucket of water and sand ready.",
        "Wear cotton clothes, not loose silky ones.",
        "Light crackers with a long agarbatti, at arm's length.",
        "Never pick up a cracker that did not burst."
    ]


def get_budget():
    while True:
        try:
            budget = int(input("Enter your budget: Rs."))
            if budget > 0:
                return budget
            print("Budget must be more than 0.")
        except ValueError:
            print("Please enter a whole number.")


def show_menu(cart_total, budget):
    print("\n=== MENU ===  (Cart: Rs.", cart_total, "| Budget left: Rs.", budget - cart_total, ")")
    print("1. Add an item")
    print("2. Remove an item")
    print("3. View cart")
    print("4. Checkout")
    return input("Choose 1-4: ").strip()


def get_code_and_quantity(code_question, quantity_question):

    # Returns code and quantity, or None, None if not numbers
    try:
        code = int(input(code_question))
        quantity = int(input(quantity_question))
        return code, quantity
    except ValueError:
        print("Please enter numbers only.")
        return None, None


def add_item(items, cart, cart_total, budget):

    # Returns the new cart total
    print("\nItems:")
    for code in items:
        print("  ", code, "-", items[code]["name"], "- Rs.", items[code]["price"])

    code, quantity = get_code_and_quantity("Item code: ", "Quantity (1-10): ")

    if code is None:
        return cart_total

    if code not in items:
        print("No item with code", code)
        return cart_total

    if quantity < 1 or quantity > MAX_QUANTITY:
        print("Quantity must be 1 to 10.")
        return cart_total

    cost = items[code]["price"] * quantity

    if cart_total + cost > budget:
        can_afford = (budget - cart_total) // items[code]["price"]
        print("Not enough budget! You can afford at most", can_afford, "box(es).")
        return cart_total

    if code in cart:
        cart[code] = cart[code] + quantity
    else:
        cart[code] = quantity

    print("Added", quantity, "x", items[code]["name"], "(Rs.", cost, ")")
    return cart_total + cost


def remove_item(items, cart, cart_total):

    # Returns the new cart total
    if len(cart) == 0:
        print("Your cart is empty.")
        return cart_total

    print("\nIn your cart:")
    for code in cart:
        print("  ", code, "-", items[code]["name"], "x", cart[code])

    code, quantity = get_code_and_quantity("Item code to remove: ", "How many to remove: ")

    if code is None:
        return cart_total

    if code not in cart:
        print("That item is not in your cart.")
        return cart_total

    if quantity < 1 or quantity > cart[code]:
        print("You can remove 1 to", cart[code])
        return cart_total

    cart[code] = cart[code] - quantity
    if cart[code] == 0:
        del cart[code]

    print("Removed", quantity, "x", items[code]["name"])
    return cart_total - items[code]["price"] * quantity


def view_cart(items, cart, cart_total, budget):
    if len(cart) == 0:
        print("Your cart is empty.")
        return

    print("\nYour Cart:")
    for code in cart:
        amount = items[code]["price"] * cart[code]
        print("  ", items[code]["name"], "x", cart[code], "= Rs.", amount)
    print("Total: Rs.", cart_total, "| Budget left: Rs.", budget - cart_total)


def get_discount(subtotal):
    if subtotal >= DISCOUNT_LIMIT:
        return subtotal * DISCOUNT_PERCENT / 100
    return 0


def print_bill(name, items, cart, cart_total, budget, safety_tips):
    print("\n----- DIWALI BILL -----")
    print("Customer:", name)

    if len(cart) == 0:
        print("No crackers bought. Happy and quiet Diwali!")
    else:
        for code in cart:
            amount = items[code]["price"] * cart[code]
            print(items[code]["name"], "|", cart[code], "x Rs.", items[code]["price"], "= Rs.", amount)

        discount = get_discount(cart_total)
        total = cart_total - discount

        print("\nSubtotal: Rs.", cart_total)
        print("Diwali Discount: Rs.", discount)
        print("Total to Pay: Rs.", total)
        print("Money Left from Budget: Rs.", budget - total)

    print("\nFire Safety Tips:")
    for tip in safety_tips:
        print("  *", tip)

    print("\nHappy Diwali,", name + "! 🪔")


# Main Program

items = get_items()
safety_tips = get_safety_tips()

print("----- DIWALI CRACKERS BUDGET SHOP -----")
name = input("Enter your name: ")
budget = get_budget()

cart = {}
cart_total = 0

while True:
    choice = show_menu(cart_total, budget)

    if choice == "1":
        cart_total = add_item(items, cart, cart_total, budget)
    elif choice == "2":
        cart_total = remove_item(items, cart, cart_total)
    elif choice == "3":
        view_cart(items, cart, cart_total, budget)
    elif choice == "4":
        break
    else:
        print("Please choose 1, 2, 3 or 4.")

print_bill(name, items, cart, cart_total, budget, safety_tips)
