"""Personal Expense Tracker — a simple command-line app in Python.

Features:
- Add an expense (date, category, amount, note)
- View all expenses
- Monthly summary by category
- Data is saved in a JSON file, so it stays between runs

Run:  python expense_tracker.py
"""

import json
import os
from datetime import date

DATA_FILE = "expenses.json"


def load_expenses():
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, "r") as f:
        return json.load(f)


def save_expenses(expenses):
    with open(DATA_FILE, "w") as f:
        json.dump(expenses, f, indent=2)


def add_expense(expenses):
    category = input("Category (Food/Travel/Shopping/Study/Other): ").strip() or "Other"
    try:
        amount = float(input("Amount (Rs): "))
    except ValueError:
        print("Please enter a valid amount.")
        return
    note = input("Note: ").strip()
    expenses.append({
        "date": str(date.today()),
        "category": category,
        "amount": amount,
        "note": note,
    })
    save_expenses(expenses)
    print(f"Added: Rs {amount:.2f} for {category}")


def view_expenses(expenses):
    if not expenses:
        print("No expenses yet.")
        return
    print("\nDate        Category     Amount     Note")
    print("-" * 50)
    for e in expenses:
        print(f"{e['date']}  {e['category']:<12} Rs {e['amount']:<8.2f} {e['note']}")
    print("-" * 50)
    print(f"Total: Rs {sum(e['amount'] for e in expenses):.2f}")


def monthly_summary(expenses):
    month = input("Month (YYYY-MM), blank for current: ").strip() or str(date.today())[:7]
    filtered = [e for e in expenses if e["date"].startswith(month)]
    if not filtered:
        print(f"No expenses in {month}.")
        return
    by_category = {}
    for e in filtered:
        by_category[e["category"]] = by_category.get(e["category"], 0) + e["amount"]
    print(f"\nSummary for {month}")
    for category, total in sorted(by_category.items(), key=lambda x: -x[1]):
        print(f"  {category:<12} Rs {total:.2f}")
    print(f"  {'TOTAL':<12} Rs {sum(by_category.values()):.2f}")


def main():
    expenses = load_expenses()
    while True:
        print("\n=== Expense Tracker ===")
        print("1. Add expense")
        print("2. View all expenses")
        print("3. Monthly summary")
        print("4. Exit")
        choice = input("Choose (1-4): ").strip()
        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            view_expenses(expenses)
        elif choice == "3":
            monthly_summary(expenses)
        elif choice == "4":
            print("Bye!")
            break
        else:
            print("Invalid choice, try again.")


if __name__ == "__main__":
    main()
