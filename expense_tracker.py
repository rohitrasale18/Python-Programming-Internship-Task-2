import csv
import os
from datetime import datetime

# File to store expenses
FILE_NAME = "expenses.csv"

# Ensure CSV file exists with headers
def initialize_file():
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, mode="w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["Date", "Category", "Description", "Amount"])

# Add a new expense
def add_expense():
    date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    category = input("Enter category (Food, Travel, Shopping, etc.): ")
    description = input("Enter description: ")
    try:
        amount = float(input("Enter amount: "))
    except ValueError:
        print("❌ Invalid amount. Please enter a number.")
        return

    with open(FILE_NAME, mode="a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([date, category, description, amount])

    print("✅ Expense added successfully!\n")

# View all expenses
def view_expenses():
    if not os.path.exists(FILE_NAME):
        print("No expenses recorded yet.")
        return

    with open(FILE_NAME, mode="r") as file:
        reader = csv.reader(file)
        expenses = list(reader)

        if len(expenses) <= 1:
            print("No expenses found.")
            return

        print("\n📋 Saved Expenses:")
        for row in expenses:
            print(row)
        print()

# Calculate total spending
def total_expenses():
    if not os.path.exists(FILE_NAME):
        print("No expenses recorded yet.")
        return

    total = 0
    with open(FILE_NAME, mode="r") as file:
        reader = csv.DictReader(file)
        for row in reader:
            total += float(row["Amount"])

    print(f"\n💰 Total Expenses: {total:.2f}\n")

# Main menu
def main():
    initialize_file()
    while True:
        print("===== Expense Tracker =====")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Show Total Spending")
        print("4. Exit")

        choice = input("Choose an option (1-4): ")

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            total_expenses()
        elif choice == "4":
            print("👋 Exiting... Goodbye!")
            break
        else:
            print("❌ Invalid choice. Please try again.\n")

if __name__ == "__main__":
    main()
