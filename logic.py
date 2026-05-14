def add_expense(expenses, amount, category, date, description):
    """Add a new expense to the list."""

    expense = {
        "amount": amount,
        "category": category,
        "date": date,
        "description": description
    }

    expenses.append(expense)