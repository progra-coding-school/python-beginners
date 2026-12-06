
# Shop Bill with Discount

name = input("Enter customer name: ")

# Get the first item
item1 = input("Enter item 1 name: ")
price1 = int(input("Enter item 1 price: Rs."))
qty1 = int(input("Enter item 1 quantity: "))

# Get the second item
item2 = input("Enter item 2 name: ")
price2 = int(input("Enter item 2 price: Rs."))
qty2 = int(input("Enter item 2 quantity: "))

# Get the third item
item3 = input("Enter item 3 name: ")
price3 = int(input("Enter item 3 price: Rs."))
qty3 = int(input("Enter item 3 quantity: "))

# Calculate the cost of each item
cost1 = price1 * qty1
cost2 = price2 * qty2
cost3 = price3 * qty3

# Calculate the subtotal
subtotal = cost1 + cost2 + cost3

# Decide the discount percent
if subtotal >= 1000:
    discount_percent = 10

elif subtotal >= 500:
    discount_percent = 5

else:
    discount_percent = 0

# Calculate the discount and final amount
discount = subtotal * discount_percent / 100
final_amount = subtotal - discount

print("\n----- SHOP BILL -----")
print("Customer Name:", name)
print(item1, "x", qty1, "= Rs.", cost1)
print(item2, "x", qty2, "= Rs.", cost2)
print(item3, "x", qty3, "= Rs.", cost3)
print("Subtotal: Rs.", subtotal)
print("Discount (", discount_percent, "%): Rs.", discount)
print("Final Amount: Rs.", final_amount)
