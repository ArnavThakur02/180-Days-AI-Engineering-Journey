
import json
import os

FILE_NAME = "expenses.json"

expenses = []


# Load existing expenses
def load_expenses():
    global expenses

    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            expenses = json.load(file)


# Save expenses
def save_expenses():
    with open(FILE_NAME, "w") as file:
        json.dump(expenses, file, indent=4)


# Add a new expense
def add_expense():
    try:
        amount = float(input("Enter amount: "))

        if amount <= 0:
            print("Amount must be greater than zero.")
            return

        category = input("Enter category: ").strip()
        description = input("Enter description: ").strip()

        if not category or not description:
            print("Category and description cannot be empty.")
            return

        expense = {
            "amount": amount,
            "category": category,
            "description": description
        }

        expenses.append(expense)
        save_expenses()

        print("Expense added successfully!")

    except ValueError:
        print("Please enter a valid amount.")


# View all expenses
def view_expenses():
    if not expenses:
        print("No expenses recorded.")
        return

    print("\n----- ALL EXPENSES -----")

    for index, expense in enumerate(expenses, start=1):
        print(f"\nExpense {index}")
        print(f"Amount: Rs. {expense['amount']:.2f}")
        print(f"Category: {expense['category']}")
        print(f"Description: {expense['description']}")


# Calculate total expenses
def total_expenses():
    total = sum(expense["amount"] for expense in expenses)

    print(f"\nTotal Expenses: Rs. {total:.2f}")


# Show category-wise expenses
def category_summary():
    if not expenses:
        print("No expenses recorded.")
        return

    categories = {}

    for expense in expenses:
        category = expense["category"]
        amount = expense["amount"]

        categories[category] = categories.get(category, 0) + amount

    print("\n----- CATEGORY SUMMARY -----")

    for category, amount in categories.items():
        print(f"{category}: Rs. {amount:.2f}")


# Main menu
def main():
    load_expenses()

    while True:
        print("\n========== EXPENSE LOGGER ==========")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Total Expenses")
        print("4. Category-wise Summary")
        print("5. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            add_expense()

        elif choice == "2":
            view_expenses()

        elif choice == "3":
            total_expenses()

        elif choice == "4":
            category_summary()

        elif choice == "5":
            print("Thank you for using Expense Logger!")
            break

        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()
