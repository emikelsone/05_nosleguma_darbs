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

def delete_expense(expenses, index):
    """Delete expense by index."""

    if 0 <= index < len(expenses):
        expenses.pop(index)
        return True

    return False

def filter_by_month(expenses, month):
    """Filter expenses by month."""

    filtered = []

    for expense in expenses:

        if expense["date"].startswith(month):
            filtered.append(expense)

    return filtered

def category_summary(expenses):
    """Calculate total expenses by category."""

    summary = {}

    for expense in expenses:

        category = expense["category"]
        amount = expense["amount"]

        if category in summary:
            summary[category] += amount

        else:
            summary[category] = amount

    return summary
