import sqlite3

# Add Expense
def add_expense():
    conn = sqlite3.connect("expenses.db")
    cursor = conn.cursor()

    date = input("Enter Date (YYYY-MM-DD): ")
    category = input("Enter Category: ")
    try:
        amount = float(input("Enter Amount: "))
    except ValueError:
        print("Invalid Amount!")
        return
    description = input("Enter Description: ")

    cursor.execute(
        "INSERT INTO expenses (date, category, amount, description) VALUES (?, ?, ?, ?)",
        (date, category, amount, description)
    )

    conn.commit()
    conn.close()

    print("Expense Added Successfully!")

# View Expenses
def view_expenses():
    conn = sqlite3.connect("expenses.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM expenses")
    expenses = cursor.fetchall()

    print("\n" + "=" * 80)
    print(" " * 30 + "ALL EXPENSES")
    print("=" * 80)

    if not expenses:
        print("No expenses found.")
    else:
        print(f"{'ID':<5}{'Date':<15}{'Category':<20}{'Amount':<12}{'Description'}")
        print("-" * 80)

        for expense in expenses:
            print(
                f"{expense[0]:<5}{expense[1]:<15}{expense[2]:<20}{expense[3]:<12}{expense[4]}"
            )

    conn.close()

# Monthly Report
def monthly_report():
    conn = sqlite3.connect("expenses.db")
    cursor = conn.cursor()

    cursor.execute("SELECT SUM(amount) FROM expenses")
    total = cursor.fetchone()[0]

    print("\n" + "=" * 50)
    print("MONTHLY EXPENSE REPORT")
    print("=" * 50)

    if total is None:
        print("No expenses available.")
    else:
        print(f"\nTotal Expenses: ₹{total:.2f}\n")

        cursor.execute("""
        SELECT category, SUM(amount)
        FROM expenses
        GROUP BY category
        """)

        reports = cursor.fetchall()

        print("Category-wise Expenses:")
        print("-" * 30)

        for category, amount in reports:
            print(f"{category:<15} ₹{amount:.2f}")

    conn.close()

# Update Expense
def update_expense():
    view_expenses()

    conn = sqlite3.connect("expenses.db")
    cursor = conn.cursor()

    expense_id = input("\nEnter Expense ID to Update: ")

    new_date = input("Enter New Date: ")
    new_category = input("Enter New Category: ")
    try:
        new_amount = float(input("Enter New Amount: "))
    except ValueError:
        print("Invalid Amount!")
        return
    new_description = input("Enter New Description: ")

    cursor.execute("""
        UPDATE expenses
        SET date=?, category=?, amount=?, description=?
        WHERE id=?
    """, (new_date, new_category, new_amount, new_description, expense_id))

    conn.commit()
    conn.close()

    print("Expense Updated Successfully!")

# Delete Expense
def delete_expense():
    view_expenses()

    conn = sqlite3.connect("expenses.db")
    cursor = conn.cursor()

    expense_id = input("\nEnter Expense ID to Delete: ")

    confirm = input("Are you sure? (y/n): ")
    if confirm.lower() != "y":
        print("Deletion Cancelled.")
        conn.close()
        return

    cursor.execute(
        "DELETE FROM expenses WHERE id=?",
        (expense_id,)
    )

    conn.commit()
    conn.close()

    print("Expense Deleted Successfully!")

# Main Menu
while True:
    print("\n")
    print("=" * 35)
    print("      EXPENSE TRACKER")
    print("=" * 35)
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Update Expense")
    print("4. Delete Expense")
    print("5. Monthly Report")
    print("6. Exit")

    choice = input("\nEnter Your Choice (1-6): ")

    if choice == "1":
        add_expense()

    elif choice == "2":
        view_expenses()

    elif choice == "3":
        update_expense()

    elif choice == "4":
        delete_expense()

    elif choice == "5":
        monthly_report()

    elif choice == "6":
        print("\nThank You For Using Expense Tracker!")
        break

    else:
        print("\nInvalid Choice! Please Try Again.")