from storage import load_expenses, save_expenses
from logic import add_expense


expenses = load_expenses()

print("Add new expense")

amount = float(input("Enter amount: "))
category = input("Enter category: ")
date = input("Enter date (YYYY-MM-DD): ")
description = input("Enter description: ")

add_expense(expenses, amount, category, date, description)

save_expenses(expenses)

print("Expense added successfully!")