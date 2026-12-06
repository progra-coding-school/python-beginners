def get_person_details():
    name = input("please enter your name")
    budget = float(input("please enter your budget"))
    return name, budget


def get_categary_and_amount():
    category1 = input("Enter the 1 expense category : ")
    amount1 = float(input("Enter the expense amount: "))

    category2 = input("Enter the 2expense category :")
    amount2 = float(input("Enter the expense amount:"))

    category3 = input("Enter the 3expense category : ")
    amount3 = float(input("Enter the expense amount:"))
    return category1, amount1, category2, amount2, category3, amount3


def get_total_expence():
    total_expences = amount1 + amount2 + amount3
    return total_expences


def get_remaining_budget():
    remaining_expences = budget - total_expences
    return remaining_budget


def result_report(name, budget, category1_and_amount, category2_and_amount, category3_and_amount, total_expences,
                  remaining_expences):
    print("\n--- EXPENSE REPORT ---")
    print("name:", name)
    print("budget", budget)
    print("expense1:", category1, "-INR", amount1)
    print("expense2:", category2, "-INR", amount2)
    print("expense3:", category3, "-INR", amount3)
    print(" total expences:-INR", total_expences)
    print("remaining budget: -INR", remaining_expences)


def get_within_budget_and_exceeded_budget():
    if total_expences > budget:
        print("status: budget exceeded")
    else:
        print("status: within budget")
    return total_expences > budget


def main():
    name, budget = get_person_details()

    category1, amount1, category2, amount2, category3, amount3 = get_categary_and_amount()

    total_expences = get_total_expence()

    remaining_expences = get_remaining_budget()

    total_expences > budget = get_within_budget_and_exceeded_budget()

    result_report(name, budget, category1, amount1, category2, amount2, category3, amount3, total_expences,
                  remaining_budget, total_expences > budget)


main()