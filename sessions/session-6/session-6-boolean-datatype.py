
is_success = True
print(type(is_success))

is_success = False
print(type(is_success))

is_success = bool(1)
print(type(is_success))

is_success = bool(0)
print(type(is_success))

is_success = bool(10)
print(type(is_success))

is_success = bool(-5)
print(type(is_success))

is_success = bool("True")
print(type(is_success))

is_success = bool("False")
print(type(is_success))

is_success = bool("")
print(type(is_success))

is_success = "True"  # Boolean value inside Double Quotes
print(type(is_success))

is_success = 'False'  # Boolean value inside Single Quotes
print(type(is_success))

is_success = """True"""  # Boolean value inside Triple Quotes
print(type(is_success))

is_success = 10 > 5  # Comparison
print(type(is_success))

is_success = 10 < 5  # Comparison
print(type(is_success))

is_success = input("Is the task completed? ")
print(type(is_success))

is_success = bool(input("Enter a value: "))
print(type(is_success))
