
from storage import load_expenses, save_expenses
from export import export_to_csv

from logic import (
    add_expense,
    show_expenses,
    delete_expense,
    filter_by_month,
    category_summary
)

expenses = load_expenses()


while True:

    print("\nExpense Tracker")
    print("1. Add expense")
    print("2. Show expenses")
    print("3. Delete expense")
    print("4. Filter by month")
    print("5. Category summary")
    print("6. Export to CSV")
    print("7. Exit")

    choice = input("Choose option: ")

    if choice == "1":

        try:
            amount = float(input("Enter amount: "))
        except ValueError:
            print("Please enter a valid number for the amount.")
            continue

        category = input("Enter category: ")
        date = input("Enter date (YYYY-MM-DD): ")
        description = input("Enter description: ")

        add_expense(expenses, amount, category, date, description)

        save_expenses(expenses)

        print("Expense added successfully!")

    elif choice == "2":

        show_expenses(expenses)

    elif choice == "3":

        show_expenses(expenses)

        try:
            index = int(input("Enter expense index to delete: ")) - 1

            if delete_expense(expenses, index):
                save_expenses(expenses)
                print("Expense deleted successfully!")

            else:
                print("Invalid expense index.")

        except ValueError:
            print("Please enter a valid number.")

    elif choice == "4":
        month = input("Enter month (YYYY-MM): ")

        filtered_expenses = filter_by_month(expenses, month)

        show_expenses(filtered_expenses)
   
   
    elif choice == "5":

        summary = category_summary(expenses)

        print("\nCategory Summary:")
        for category, total in summary.items():
            print(f"{category}: {total:.2f} EUR")

    elif choice == "6":

        export_to_csv(expenses)
        print("Expenses exported to expenses.csv")

    elif choice == "7":

        print("Goodbye!")
        break

    else:
        print("Invalid option.")