
# Password Strength Checker Using Functions
# Safety rule: never type your REAL password here. Use made-up passwords!

# Minimum length for a good password (constant)
MIN_LENGTH = 8


def get_details():
    name = input("Enter your name: ")
    password = input("Enter a password to check: ")
    return name, password


def check_rules(password):
    has_length = len(password) >= MIN_LENGTH
    has_capital = password != password.lower()      # .lower() changed something, so there was a capital
    has_small = password != password.upper()        # .upper() changed something, so there was a small letter
    has_number_or_symbol = not password.isalpha()   # not ONLY letters
    has_symbol = not password.isalnum()             # not ONLY letters and numbers
    return has_length, has_capital, has_small, has_number_or_symbol, has_symbol


def is_name_used(name, password):
    name_used = name.lower() in password.lower()
    return name_used


def calculate_score(has_length, has_capital, has_small,
                    has_number_or_symbol, has_symbol):
    score = 0

    if has_length:
        score = score + 1

    if has_capital:
        score = score + 1

    if has_small:
        score = score + 1

    if has_number_or_symbol:
        score = score + 1

    if has_symbol:
        score = score + 1

    return score


def get_strength(score, name_used):

    if name_used:
        strength = "WEAK - Never use your name in a password!"

    elif score == 5:
        strength = "VERY STRONG"

    elif score == 4:
        strength = "STRONG"

    elif score == 3:
        strength = "MEDIUM"

    else:
        strength = "WEAK"

    return strength


def build_tips(has_length, has_capital, has_small,
               has_number_or_symbol, has_symbol, name_used):
    tips = ""

    if not has_length:
        tips = tips + "Use at least 8 characters. "

    if not has_capital:
        tips = tips + "Add a CAPITAL letter. "

    if not has_small:
        tips = tips + "Add a small letter. "

    if not has_number_or_symbol:
        tips = tips + "Add a number. "

    if not has_symbol:
        tips = tips + "Add a symbol like @ # $. "

    if name_used:
        tips = tips + "Remove your name. "

    if tips == "":
        tips = "None. Great password!"

    return tips


def display_report(has_length, has_capital, has_small, has_number_or_symbol,
                   has_symbol, name_used, score, strength, tips):
    print("\n----- PASSWORD REPORT -----")
    print("1. At least", MIN_LENGTH, "characters:", has_length)
    print("2. Has a CAPITAL letter:", has_capital)
    print("3. Has a small letter:", has_small)
    print("4. Has a number or symbol:", has_number_or_symbol)
    print("5. Has a special symbol:", has_symbol)
    print("Contains your name:", name_used)
    print("\nScore:", score, "/ 5")
    print("Strength:", strength)
    print("Tips:", tips)


# Main Program

name, password = get_details()

has_length, has_capital, has_small, has_number_or_symbol, has_symbol = check_rules(password)

name_used = is_name_used(name, password)

score = calculate_score(has_length, has_capital, has_small,
                        has_number_or_symbol, has_symbol)

strength = get_strength(score, name_used)

tips = build_tips(has_length, has_capital, has_small,
                  has_number_or_symbol, has_symbol, name_used)

display_report(has_length, has_capital, has_small, has_number_or_symbol,
               has_symbol, name_used, score, strength, tips)
