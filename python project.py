import csv
import os
from datetime import datetime

FILE_NAME = "expenses.csv"


# -------------------- Helper Functions --------------------
def init_file():
    """Create CSV file with headers if not exists."""
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["ID", "Amount", "Category", "Note", "Date"])


def load_expenses():
    """Load all expenses from CSV."""
    expenses = []
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            reader = csv.DictReader(file)
            for row in reader:
                expenses.append(row)
    return expenses


def save_expense(amount, category, note, date):
    """Save a new expense into the CSV."""
    expenses = load_expenses()
    new_id = len(expenses) + 1

    with open(FILE_NAME, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([new_id, amount, category, note, date])

    print("\n✔ Expense added successfully!\n")


def display_expenses():
    """Print all expenses in table form."""
    expenses = load_expenses()
    if not expenses:
        print("\nNo expenses found.\n")
        return

    print("\n----------- All Expenses -----------")
    print("{:<5} {:<10} {:<15} {:<20} {:<12}".format("ID", "Amount", "Category", "Note", "Date"))
    print("-" * 65)

    for e in expenses:
        print("{:<5} {:<10} {:<15} {:<20} {:<12}".format(
            e["ID"], e["Amount"], e["Category"], e["Note"], e["Date"]
        ))
    print()


def delete_expense(expense_id):
    """Delete an expense by ID."""
    expenses = load_expenses()
    new_data = [e for e in expenses if e["ID"] != str(expense_id)]

    if len(new_data) == len(expenses):
        print("\n❌ ID not found.\n")
        return

    with open(FILE_NAME, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["ID", "Amount", "Category", "Note", "Date"])

        for idx, e in enumerate(new_data, start=1):
            writer.writerow([idx, e["Amount"], e["Category"], e["Note"], e["Date"]])

    print("\n✔ Expense deleted successfully!\n")


def summary():
    """Show monthly and category-wise summary."""
    expenses = load_expenses()
    if not expenses:
        print("\nNo expenses to summarize.\n")
        return

    total = 0
    category_totals = {}

    for e in expenses:
        amt = float(e["Amount"])
        total += amt

        category_totals[e["Category"]] = category_totals.get(e["Category"], 0) + amt

    print("\n----------- Expense Summary -----------")
    print(f"Total Expenses: ₹{total:.2f}\n")

    print("Category-wise Breakdown:")
    for cat, amt in category_totals.items():
        print(f"  - {cat}: ₹{amt:.2f}")

    print("---------------------------------------\n")


# -------------------- Main Program --------------------
def main():
    init_file()

    while True:
        print("===== EXPENSE TRACKER =====")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Delete Expense")
        print("4. Summary")
        print("5. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            amount = input("Enter amount: ₹")
            category = input("Enter category (Food, Travel, Shopping, etc): ")
            note = input("Enter note: ")
            date = datetime.now().strftime("%Y-%m-%d")

            save_expense(amount, category, note, date)

        elif choice == "2":
            display_expenses()

        elif choice == "3":
            id_to_delete = input("Enter Expense ID to delete: ")
            delete_expense(id_to_delete)

        elif choice == "4":
            summary()

        elif choice == "5":
            print("\nThank you! Exiting...\n")
            break

        else:
            print("\nInvalid choice! Try again.\n")


if __name__ == "__main__":
    main()
