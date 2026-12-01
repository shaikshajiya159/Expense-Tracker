import json
import csv
import os
from datetime import date

FILE = "expenses.json"


def load_expenses():
    if os.path.exists(FILE):
        with open(FILE, "r") as f:
            return json.load(f)
    return []


def save_expenses(expenses):
    with open(FILE, "w") as f:
        json.dump(expenses, f, indent=2)


def add_expense(expenses):
    try:
        amount = float(input("Amount: "))
        if amount <= 0:
            print("Amount must be greater than zero.")
            return
    except ValueError:
        print("Please enter a valid number.")
        return

    category = input("Category: ").strip().lower() or "other"
    note = input("Note (optional): ").strip()

    expenses.append({
        "date": str(date.today()),
        "amount": amount,
        "category": category,
        "note": note
    })

    save_expenses(expenses)
    print("Expense added!")


def view_expenses(expenses):
    if not expenses:
        print("No expenses found.")
        return

    print("\n--- All Expenses ---")

    for i, expense in enumerate(expenses, start=1):
        print(
            f"{i}. {expense['date']} | "
            f"Rs.{expense['amount']:.2f} | "
            f"{expense['category']} | "
            f"{expense['note']}"
        )


def delete_expense(expenses):
    view_expenses(expenses)

    if not expenses:
        return

    try:
        number = int(input("Enter expense number to delete: "))

        if number < 1 or number > len(expenses):
            print("Invalid expense number.")
            return

        removed = expenses.pop(number - 1)
        save_expenses(expenses)

        print("Deleted:", removed["category"], removed["amount"])

    except ValueError:
        print("Please enter a valid number.")

def show_total(expenses):
    total = sum(e["amount"] for e in expenses)
    print(f"\nTotal Expenses: Rs.{total:.2f}")

def monthly_summary(expenses):
    month = input("Enter month (YYYY-MM): ")

    total = 0

    for expense in expenses:
        if expense["date"].startswith(month):
            total += expense["amount"]

    print(f"Total expenses for {month}: Rs.{total:.2f}")

def search_category(expenses):
    category = input("Enter category to search: ").strip().lower()

    found = False

    for expense in expenses:
        if expense["category"] == category:
            print(
                expense["date"],
                expense["amount"],
                expense["category"],
                expense["note"]
            )
            found = True

    if not found:
        print("No expenses found in this category.")

def category_totals(expenses):
    if not expenses:
        print("No expenses found.")
        return

    totals = {}

    for expense in expenses:
        category = expense["category"]
        totals[category] = totals.get(category, 0) + expense["amount"]

    print("\n--- Category-wise Expenses ---")

    for category, amount in totals.items():
        print(f"{category}: Rs.{amount:.2f}")

def export_csv(expenses):
    if not expenses:
        print("No expenses to export.")
        return

    with open("expenses.csv", "w", newline="") as f:
        writer = csv.DictWriter(
            f,
            fieldnames=["date", "amount", "category", "note"]
        )

        writer.writeheader()
        writer.writerows(expenses)

    print("Expenses exported to expenses.csv!")

def main():
    expenses = load_expenses()

    while True:
        print("\n===== EXPENSE TRACKER =====")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Show Total")
        print("4. Category-wise Total")
        print("5. Delete Expense")
        print("6. Monthly Summary")
        print("7. Search by Category")
        print("8. Export to CSV")
        print("9. Exit")

        choice = input("Enter your choice: ")
        if choice == "1":
          add_expense(expenses)

        elif choice == "2":
          view_expenses(expenses)

        elif choice == "3":
          show_total(expenses)

        elif choice == "4":
          category_totals(expenses)

        elif choice == "5":
          delete_expense(expenses)

        elif choice == "6":
          monthly_summary(expenses)

        elif choice == "7":
           search_category(expenses)

        elif choice == "8":
            export_csv(expenses)

        elif choice == "9":
            print("Thank you for using Expense Tracker!")
        break

    else:
     print("Invalid choice. Try again.")
        

if __name__ == "__main__":
    main()