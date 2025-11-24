import pandas as pd
import matplotlib.pyplot as plt
import os
from datetime import datetime

CSV_FILE = "expenses.csv"

# Create file if not exists
if not os.path.exists(CSV_FILE):
    df = pd.DataFrame(columns=["Date", "Category", "Amount"])
    df.to_csv(CSV_FILE, index=False)


def add_expense():
    date = input("Enter date (YYYY-MM-DD) or press Enter for today: ")
    if date == "":
        date = datetime.today().strftime("%Y-%m-%d")

    category = input("Enter category (Food, Travel, Bills, Shopping, etc): ")
    amount = float(input("Enter amount: "))

    df = pd.read_csv(CSV_FILE)
    new_entry = {"Date": date, "Category": category, "Amount": amount}
    df = df.append(new_entry, ignore_index=True)
    df.to_csv(CSV_FILE, index=False)

    print("\n✔ Expense Added Successfully!\n")


def view_expenses():
    df = pd.read_csv(CSV_FILE)
    if df.empty:
        print("\nNo expenses found.\n")
    else:
        print("\n==== ALL EXPENSES ====")
        print(df.to_string(index=False))
        print()


def plot_expenses():
    df = pd.read_csv(CSV_FILE)
    if df.empty:
        print("\nNo data to plot.\n")
        return

    category_group = df.groupby("Category")["Amount"].sum()

    category_group.plot(kind="bar")
    plt.title("Expenses by Category")
    plt.ylabel("Total Amount")
    plt.xlabel("Category")
    plt.show()


def monthly_summary():
    df = pd.read_csv(CSV_FILE)
    if df.empty:
        print("\nNo data available.\n")
        return

    df["Date"] = pd.to_datetime(df["Date"])
    df["Month"] = df["Date"].dt.to_period("M")

    month_group = df.groupby("Month")["Amount"].sum()

    print("\n==== MONTHLY SUMMARY ====")
    print(month_group)
    print()


def main():
    while True:
        print("\n========= PERSONAL EXPENSE TRACKER =========")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. Show Expense Chart")
        print("4. Monthly Summary")
        print("5. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            plot_expenses()
        elif choice == "4":
            monthly_summary()
        elif choice == "5":
            print("\nExiting... Goodbye!")
            break
        else:
            print("Invalid option. Try again!")


if __name__ == "__main__":
    main()
