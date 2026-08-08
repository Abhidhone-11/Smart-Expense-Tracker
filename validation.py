from datetime import datetime


# ==============================
# CATEGORY VALIDATION
# ==============================
def get_category():

    while True:

        category = input("Enter Category: ").strip().title()

        if category == "":
            print("❌ Category cannot be empty.")
        else:
            return category


# ==============================
# AMOUNT VALIDATION
# ==============================
def get_amount():

    while True:

        try:
            amount = float(input("Enter Amount: "))

            if amount <= 0:
                print("❌ Amount must be greater than zero.")
                continue

            return amount

        except ValueError:
            print("❌ Please enter a valid number.")


# ==============================
# DATE VALIDATION
# ==============================
def get_date():

    while True:

        date = input("Enter Date (YYYY-MM-DD): ").strip()

        try:
            datetime.strptime(date, "%Y-%m-%d")
            return date

        except ValueError:
            print("❌ Invalid date.")
            print("Example: 2026-08-05")


# ==============================
# DESCRIPTION
# ==============================
def get_description():

    description = input("Enter Description: ").strip()

    return description


# ==============================
# EXPENSE ID VALIDATION
# ==============================
def get_expense_id(message):

    while True:

        expense_id = input(message).strip()

        if expense_id.isdigit():
            return int(expense_id)

        print("❌ Please enter a valid numeric ID.")