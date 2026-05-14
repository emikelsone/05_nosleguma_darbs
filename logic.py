def add_expense(expenses, amount, category, date, description):
    """Add a new expense to the list."""

    expense = {
        "amount": amount,
        "category": category,
        "date": date,
        "description": description
    }

    expenses.append(expense)


def show_expenses(expenses):
    """Display all expenses."""

    if not expenses:
        print("No expenses found.")
        return

    for index, expense in enumerate(expenses, start=1):
        print(
            f"{index}. "
            f"{expense['amount']} EUR | "
            f"{expense['category']} | "
            f"{expense['date']} | "
            f"{expense['description']}"
        )