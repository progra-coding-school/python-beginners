
# Diwali Crackers Budget Shop

# Settings (constants)
MAX_QUANTITY = 10
DISCOUNT_LIMIT = 500
DISCOUNT_PERCENT = 10

# Item code -> details (green crackers only)
items = {
    1: {"name": "Sparklers (box of 10)", "price": 60},
    2: {"name": "Flower Pots (box of 5)", "price": 120},
    3: {"name": "Ground Chakkar (box of 10)", "price": 100},
    4: {"name": "Pencil Crackers (box of 10)", "price": 80},
    5: {"name": "Twinkling Star (box of 10)", "price": 70},
    6: {"name": "Colour Matches (pack)", "price": 30}
}

safety_tips = [
    "Always burst crackers with an elder nearby.",
    "Keep a bucket of water and sand ready.",
    "Wear cotton clothes, not loose silky ones.",
    "Light crackers with a long agarbatti, at arm's length.",
    "Never pick up a cracker that did not burst."
]

print("----- DIWALI CRACKERS BUDGET SHOP -----")
name = input("Enter your name: ")

while True:
    try:
        budget = int(input("Enter your budget: Rs."))
        if budget > 0:
            break
        print("Budget must be more than 0.")
    except ValueError:
        print("Please enter a whole number.")

cart = {}        # item code -> quantity
cart_total = 0

while True:
    print("\n=== MENU ===  (Cart: Rs.", cart_total, "| Budget left: Rs.", budget - cart_total, ")")
    print("1. Add an item")
    print("2. Remove an item")
    print("3. View cart")
    print("4. Checkout")
    choice = input("Choose 1-4: ").strip()

    # ----- 1. Add an item -----
    if choice == "1":
        print("\nItems:")
        for code in items:
            print("  ", code, "-", items[code]["name"], "- Rs.", items[code]["price"])

        try:
            code = int(input("Item code: "))
            quantity = int(input("Quantity (1-10): "))
        except ValueError:
            print("Please enter numbers only.")
            continue

        if code not in items:
            print("No item with code", code)
            continue

        if quantity < 1 or quantity > MAX_QUANTITY:
            print("Quantity must be 1 to 10.")
            continue

        cost = items[code]["price"] * quantity

        if cart_total + cost > budget:
            can_afford = (budget - cart_total) // items[code]["price"]
            print("Not enough budget! You can afford at most", can_afford, "box(es).")
            continue

        if code in cart:
            cart[code] = cart[code] + quantity
        else:
            cart[code] = quantity

        cart_total = cart_total + cost
        print("Added", quantity, "x", items[code]["name"], "(Rs.", cost, ")")

    # ----- 2. Remove an item -----
    elif choice == "2":
        if len(cart) == 0:
            print("Your cart is empty.")
            continue

        print("\nIn your cart:")
        for code in cart:
            print("  ", code, "-", items[code]["name"], "x", cart[code])

        try:
            code = int(input("Item code to remove: "))
            quantity = int(input("How many to remove: "))
        except ValueError:
            print("Please enter numbers only.")
            continue

        if code not in cart:
            print("That item is not in your cart.")
            continue

        if quantity < 1 or quantity > cart[code]:
            print("You can remove 1 to", cart[code])
            continue

        cart[code] = cart[code] - quantity
        if cart[code] == 0:
            del cart[code]

        cart_total = cart_total - items[code]["price"] * quantity
        print("Removed", quantity, "x", items[code]["name"])

    # ----- 3. View cart -----
    elif choice == "3":
        if len(cart) == 0:
            print("Your cart is empty.")
        else:
            print("\nYour Cart:")
            for code in cart:
                amount = items[code]["price"] * cart[code]
                print("  ", items[code]["name"], "x", cart[code], "= Rs.", amount)
            print("Total: Rs.", cart_total, "| Budget left: Rs.", budget - cart_total)

    # ----- 4. Checkout -----
    elif choice == "4":
        break

    else:
        print("Please choose 1, 2, 3 or 4.")


# Bill
print("\n----- DIWALI BILL -----")
print("Customer:", name)

if len(cart) == 0:
    print("No crackers bought. Happy and quiet Diwali!")
else:
    for code in cart:
        amount = items[code]["price"] * cart[code]
        print(items[code]["name"], "|", cart[code], "x Rs.", items[code]["price"], "= Rs.", amount)

    if cart_total >= DISCOUNT_LIMIT:
        discount = cart_total * DISCOUNT_PERCENT / 100
    else:
        discount = 0

    total = cart_total - discount

    print("\nSubtotal: Rs.", cart_total)
    print("Diwali Discount: Rs.", discount)
    print("Total to Pay: Rs.", total)
    print("Money Left from Budget: Rs.", budget - total)

print("\nFire Safety Tips:")
for tip in safety_tips:
    print("  *", tip)

print("\nHappy Diwali,", name + "! 🪔")
