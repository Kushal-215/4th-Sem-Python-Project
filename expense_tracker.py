import json
import os
from datetime import datetime

DATA_FILE = "expenses.json"

def load_expenses():
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, "r") as file:
        return json.load(file)

def save_expenses(expenses):
    with open(DATA_FILE, "w") as file:
        json.dump(expenses, file, indent=4)

def add_expense():
    print("\n--- Add Expense ---")
    title = input("Enter expense title: ")
    amount = float(input("Enter amount (Rs): "))
    category = input("Enter category: ")

    expense = {
        "title": title,
        "amount": amount,
        "category": category,
        "date": datetime.now().strftime("%Y-%m-%d %H:%M")
    }

    expenses = load_expenses()
    expenses.append(expense)
    save_expenses(expenses)
    print("✓ Expense added successfully!\n")

def view_expenses():
    print("\n--- All Expenses ---")
    expenses = load_expenses()

    if not expenses:
        print("No expenses recorded.\n")
        return

    for i, exp in enumerate(expenses, 1):
        print(f"{i}. {exp['title']} - Rs {exp['amount']} - {exp['category']} ({exp['date']})")
    print()

def delete_expense():
    expenses = load_expenses()

    if not expenses:
        print("\nNo expenses to delete.\n")
        return

    view_expenses()
    index = int(input("Enter the number of expense to delete: "))

    if 1 <= index <= len(expenses):
        removed = expenses.pop(index - 1)
        save_expenses(expenses)
        print(f"✓ Deleted: {removed['title']} (Rs {removed['amount']})\n")
    else:
        print("Invalid index!\n")

def show_summary():
    print("\n--- Expense Summary ---")
    expenses = load_expenses()

    if not expenses:
        print("No expenses recorded.\n")
        return

    total = sum(exp["amount"] for exp in expenses)
    print(f"Total Spent: Rs {total}")

    category_totals = {}
    for exp in expenses:
        category_totals[exp["category"]] = category_totals.get(exp["category"], 0) + exp["amount"]

    print("\nCategory-wise Summary:")
    for cat, amt in category_totals.items():
        print(f"- {cat}: Rs {amt}")
    print()
