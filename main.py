from database import (
    create_database,
    add_expense,
    view_expenses,
    delete_expense,
    update_expense,
    search_expense,
    get_report
)

from validation import (
    get_category,
    get_amount,
    get_date,
    get_description,
    get_expense_id
)


# ==============================
# DISPLAY EXPENSES
# ==============================
def display_expenses(expenses):

    if not expenses:
        print("\n❌ No expenses found.\n")
        return

    print("\n==================== EXPENSES ====================")
    print(f"{'ID':<5}{'Category':<15}{'Amount':<12}{'Date':<15}{'Description'}")
    print("-" * 70)

    for expense in expenses:
        print(
            f"{expense[0]:<5}"
            f"{expense[1]:<15}"
            f"{expense[2]:<12.2f}"
            f"{expense[3]:<15}"
            f"{expense[4]}"
        )

    print("-" * 70)


# ==============================
# MAIN PROGRAM
# ==============================
def main():

    create_database()

    while True:

        print("\n========== SMART EXPENSE TRACKER ==========")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Delete Expense")
        print("4. Update Expense")
        print("5. Search Expense")
        print("6. Monthly Report")
        print("7. Exit")

        choice = input("\nEnter your choice: ").strip()

        # ==========================
        # ADD EXPENSE
        # ==========================
        if choice == "1":

            category = get_category()
            amount = get_amount()
            date = get_date()
            description = get_description()

            add_expense(
                category,
                amount,
                date,
                description
            )

        # ==========================
        # VIEW EXPENSES
        # ==========================
        elif choice == "2":

            expenses = view_expenses()

            display_expenses(expenses)

        # ==========================
        # DELETE EXPENSE
        # ==========================
        elif choice == "3":

            expense_id = get_expense_id(
                "Enter Expense ID to delete: "
            )

            delete_expense(expense_id)

        # ==========================
        # UPDATE EXPENSE
        # ==========================
        elif choice == "4":

            expense_id = get_expense_id(
                "Enter Expense ID to update: "
            )

            category = get_category()
            amount = get_amount()
            date = get_date()
            description = get_description()

            update_expense(
                expense_id,
                category,
                amount,
                date,
                description
            )

        # ==========================
        # SEARCH EXPENSE
        # ==========================
        elif choice == "5":

            category = input(
                "Enter Category to Search: "
            ).strip().title()

            expenses = search_expense(category)

            display_expenses(expenses)

        # ==========================
        # MONTHLY REPORT
        # ==========================
        elif choice == "6":

            report = get_report()

            total = report[0] if report[0] else 0
            highest = report[1] if report[1] else 0
            lowest = report[2] if report[2] else 0
            count = report[3]

            print("\n========== MONTHLY REPORT ==========")
            print(f"Total Expenses      : ₹{total:.2f}")
            print(f"Highest Expense     : ₹{highest:.2f}")
            print(f"Lowest Expense      : ₹{lowest:.2f}")
            print(f"Number of Expenses  : {count}")
            print("====================================")

        # ==========================
        # EXIT
        # ==========================
        elif choice == "7":

            print("\n👋 Thank you for using Smart Expense Tracker!")
            break

        # ==========================
        # INVALID CHOICE
        # ==========================
        else:

            print("\n❌ Please enter a valid choice (1-7).")


# ==============================
# START PROGRAM
# ==============================
if __name__ == "__main__":
    main()
