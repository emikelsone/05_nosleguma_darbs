import json


FILE_NAME = "expenses.json"


def load_expenses():
    """Load expenses from JSON file."""

    try:
        with open(FILE_NAME, "r") as file:
            return json.load(file)

    except FileNotFoundError:
        return []

    except json.JSONDecodeError:
        return []


def save_expenses(expenses):
    """Save expenses to JSON file."""

    with open(FILE_NAME, "w") as file:
        json.dump(expenses, file, indent=4)