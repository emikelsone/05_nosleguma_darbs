import csv


def export_to_csv(expenses):
    """Export expenses to CSV file."""

    with open("expenses.csv", "w", newline="", encoding="utf-8-sig") as file:

        writer = csv.writer(file)

        writer.writerow(["Amount", "Category", "Date", "Description"])

        for expense in expenses:

            writer.writerow([
                expense["amount"],
                expense["category"],
                expense["date"],
                expense["description"]
            ])