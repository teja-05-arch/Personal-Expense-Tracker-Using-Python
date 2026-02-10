import datetime

FILE_NAME = "expenses.txt"


# Add new expense
def add_expense():
    amount = float(input("Enter amount: "))
    category = input("Enter category (Food/Travel/etc): ")
    note = input("Enter note: ")

    date = datetime.datetime.now().strftime("%Y-%m-%d")

    with open(FILE_NAME, "a") as file:
        file.write(f"{date},{amount},{category},{note}\n")

    print("Expense added successfully!\n")


# View all expenses
def view_expenses():
    try:
        with open(FILE_NAME, "r") as file:
            data = file.readlines()

            if not data:
                print("No expenses found.\n")
                return

            print("\n--- All Expenses ---")
            for line in data:
                date, amount, category, note = line.strip().split(",")
                print(f"{date} | ₹{amount} | {category} | {note}")
            print()

    except FileNotFoundError:
        print("No expense file found.\n")


# Calculate total spending
def total_expense():
    total = 0

    try:
        with open(FILE_NAME, "r") as file:
            for line in file:
                parts = line.strip().split(",")
                total += float(parts[1])

        print(f"\nTotal Expense: ₹{total}\n")

    except FileNotFoundError:
        print("No expense file found.\n")


# Main Menu
def menu():
    while True:
        print("===== EXPENSE TRACKER =====")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. View Total")
        print("4. Exit")

        choice = input("Enter choice (1-4): ")

        if choice == "1":
            add_expense()

        elif choice == "2":
            view_expenses()

        elif choice == "3":
            total_expense()

        elif choice == "4":
            print("Thank you for using Expense Tracker!")
            break

        else:
            print("Invalid choice. Try again.\n")


# Program Start
menu()
