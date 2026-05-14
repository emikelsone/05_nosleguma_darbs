from storage import load_expenses, save_expenses
from logic import add_expense, show_expenses


expenses = load_expenses()


while True:

    print("\nExpense Tracker")
    print("1. Add expense")
    print("2. Show expenses")
    print("3. Exit")

    choice = input("Choose option: ")

    if choice == "1":

        amount = float(input("Enter amount: "))
        category = input("Enter category: ")
        date = input("Enter date (YYYY-MM-DD): ")
        description = input("Enter description: ")

        add_expense(expenses, amount, category, date, description)

        save_expenses(expenses)

        print("Expense added successfully!")

    elif choice == "2":

        show_expenses(expenses)

    elif choice == "3":

        print("Goodbye!")
        break

    else:
        print("Invalid option.")