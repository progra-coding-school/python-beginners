
# Shop Bill with Discount Using Functions

def get_customer_name():
    name = input("Enter customer name: ")
    return name


def get_item(item_number):
    item = input("Enter item " + str(item_number) + " name: ")
    price = int(input("Enter item " + str(item_number) + " price: Rs."))
    quantity = int(input("Enter item " + str(item_number) + " quantity: "))
    return item, price, quantity


def calculate_item_cost(price, quantity):
    cost = price * quantity
    return cost


def calculate_discount(subtotal):

    if subtotal >= 1000:
        discount_percent = 10

    elif subtotal >= 500:
        discount_percent = 5

    else:
        discount_percent = 0

    discount = subtotal * discount_percent / 100
    return discount_percent, discount


def display_bill(name, item1, qty1, cost1, item2, qty2, cost2,
                 item3, qty3, cost3, subtotal, discount_percent,
                 discount, final_amount):
    print("\n----- SHOP BILL -----")
    print("Customer Name:", name)
    print(item1, "x", qty1, "= Rs.", cost1)
    print(item2, "x", qty2, "= Rs.", cost2)
    print(item3, "x", qty3, "= Rs.", cost3)
    print("Subtotal: Rs.", subtotal)
    print("Discount (", discount_percent, "%): Rs.", discount)
    print("Final Amount: Rs.", final_amount)


# Main Program

name = get_customer_name()

item1, price1, qty1 = get_item(1)
item2, price2, qty2 = get_item(2)
item3, price3, qty3 = get_item(3)

cost1 = calculate_item_cost(price1, qty1)
cost2 = calculate_item_cost(price2, qty2)
cost3 = calculate_item_cost(price3, qty3)

subtotal = cost1 + cost2 + cost3

discount_percent, discount = calculate_discount(subtotal)

final_amount = subtotal - discount

display_bill(name, item1, qty1, cost1, item2, qty2, cost2,
             item3, qty3, cost3, subtotal, discount_percent,
             discount, final_amount)
