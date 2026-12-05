# Lesson 9 Assignment, Leah Williams 12/4/26
import locale
locale.setlocale(locale.LC_ALL, '') # '' sets default by looking at sys settings. sets regional symbols for rest of code like $

def lineCleanup(border_option):
        ''' Border options and white space for simple code cleanup!'''
        border_option = border_option
        if border_option == 0:
            print("\n\n")
        if border_option == 1:
            print("\n")
        if border_option == 2:
            print("--------------------------------------------------------")
        if border_option == 3:
            print("========================================================")

def monthlyIncome():
    while True:
        try:
            income = float(input("Enter total income: "))
            if income < 0:
                raise ValueError("Monthly income cannot be less than 0. Please enter a positive number.")
            return income
        except ValueError as error:
            print(f"Invalid input: {error}")

def getExpenses():
    expenses = []
    while True:
        user_input = input("Enter an expense amount (or 0 to exit): ").strip()

        if user_input.lower() == "0":
            break

        try:
            balance = float(user_input)
            if balance < 0:
                raise ValueError("Expenses cannot be less than 0. Please enter a positive number.")
            expenses.append(balance)
        except ValueError as error:
            print(f"Error: {error}")

    return expenses

def main():
    print("Welcome to the Easy Budget Tool!")
    lineCleanup(2)

    monthly_income = monthlyIncome()
    lineCleanup(2)
    expense = getExpenses()

    total_expenses = sum(expense)
    remaining_budget = monthly_income - total_expenses


    lineCleanup(1)
    lineCleanup(2)
    print("Budget Review:")
    print(f"Total Income:     ${monthly_income:,.2f}")
    print(f"Total Expenses:   ${total_expenses:,.2f}")
    print(f"Remaining Budget: ${remaining_budget:,.2f}")
    lineCleanup(2)

    lineCleanup(1)
    print("Individual Expenses:")
    if not expense:
        print("Please enter a value first. Nothing here.")
    else:
        for num, amount in enumerate(expense, start=1): # numbers each item in the expenses list
            formatted_amount = locale.currency(amount, grouping=True) # adds $, grouping = True adds thousands seperator commas
            print(f"{num}. {formatted_amount}")

    print("Completed by, Leah Williams")


if __name__ == "__main__":
    main() 