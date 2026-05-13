from storage import load_expenses, save_expenses


expenses = [
    {
        "amount": 5,
        "category": "food",
        "date": "2026-05-13",
        "description": "coffee"
    }
]

save_expenses(expenses)

print("Saved successfully!")