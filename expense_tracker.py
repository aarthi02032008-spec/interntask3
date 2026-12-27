import csv
from datetime import datetime
from collections import defaultdict
import os

FILE_NAME = "expenses.csv"
FIELDS = ["date", "category", "description", "amount"]


# Create CSV file if it does not exist
def create_file():
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, "w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=FIELDS)
            writer.writeheader()


# Add Expense
def add_expense():
    print("\n===== Add Expense =====")

    while True:
        date = input("Enter Date (YYYY-MM-DD): ")
        try:
            datetime.strptime(date, "%Y-%m-%d")
            break
        except ValueError:
            print("Invalid date format!")

    category = input("Enter Category: ")
    description = input("Enter Description: ")

    while True:
        try:
            amount = float(input("Enter Amount: "))
            if amount < 0:
                print("Amount cannot be negative.")
            else:
                break
        except ValueError:
            print("Enter a valid amount.")

    with open(FILE_NAME, "a", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS)
        writer.writerow({
            "date": date,
            "category": category,
            "description": description,
            "amount": amount
        })

    print("Expense Added Successfully!")


# View Expenses
def view_expenses():
    print("\n===== All Expenses =====")

    with open(FILE_NAME, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        print("{:<12} {:<15} {:<25} {:<10}".format(
            "Date", "Category", "Description", "Amount"))
        print("-" * 65)

        found = False

        for row in reader:
            found = True
            print("{:<12} {:<15} {:<25} {:<10}".format(
                row["date"],
                row["category"],
                row["description"],
                row["amount"]
            ))

        if not found:
            print("No expenses found.")


# Filter by Category
def filter_category():
    category = input("Enter Category: ").lower()

    print("\nFiltered Expenses\n")

    with open(FILE_NAME, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        found = False

        for row in reader:
            if row["category"].lower() == category:
                found = True
                print(row)

        if not found:
            print("No matching records found.")


# Filter by Month
def filter_month():
    month = input("Enter Month (YYYY-MM): ")

    print("\nExpenses for", month)

    with open(FILE_NAME, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        found = False

        for row in reader:
            if row["date"].startswith(month):
                found = True
                print(row)

        if not found:
            print("No records found.")


# Summary
def summary():

    totals = defaultdict(float)

    grand_total = 0

    biggest = 0
    biggest_expense = None

    with open(FILE_NAME, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            amount = float(row["amount"])

            totals[row["category"]] += amount
            grand_total += amount

            if amount > biggest:
                biggest = amount
                biggest_expense = row

    print("\n===== Expense Summary =====")

    for category, total in totals.items():
        print(f"{category:<15}: ₹{total:.2f}")

    print("---------------------------")
    print("Grand Total :", f"₹{grand_total:.2f}")

    if biggest_expense:
        print("\nBiggest Expense")
        print(biggest_expense)


# Main Menu
def main():

    create_file()

    while True:

        print("\n========== Expense Tracker ==========")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. Filter by Category")
        print("4. Filter by Month")
        print("5. Summary")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_expense()

        elif choice == "2":
            view_expenses()

        elif choice == "3":
            filter_category()

        elif choice == "4":
            filter_month()

        elif choice == "5":
            summary()

        elif choice == "6":
            print("Thank You!")
            break

        else:
            print("Invalid Choice!")


if __name__ == "__main__":
    main()