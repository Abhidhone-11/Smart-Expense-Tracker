import sqlite3
import os
import sys


def get_database_path():

    if getattr(sys, "frozen", False):
        # Running as EXE
        folder = os.path.dirname(sys.executable)
    else:
        # Running normally with Python
        folder = os.path.dirname(os.path.abspath(__file__))

    return os.path.join(folder, "expense.db")


def get_connection():

    db_path = get_database_path()

    return sqlite3.connect(db_path)


# ======================================
# Create Database
# ======================================

def create_database():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS expenses(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            category TEXT NOT NULL,
            amount REAL NOT NULL,
            date TEXT NOT NULL,
            description TEXT
        )
    """)

    conn.commit()
    conn.close()


# ======================================
# Add Expense
# ======================================

def add_expense(category, amount, date, description):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO expenses(category, amount, date, description)
        VALUES (?, ?, ?, ?)
    """, (category, amount, date, description))

    conn.commit()
    conn.close()


# ======================================
# View Expenses
# ======================================

def view_expenses():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT *
        FROM expenses
        ORDER BY id
    """)

    expenses = cursor.fetchall()

    conn.close()

    return expenses


# ======================================
# Delete Expense
# ======================================

def delete_expense(expense_id):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        DELETE FROM expenses
        WHERE id=?
    """, (expense_id,))

    conn.commit()
    conn.close()


# ======================================
# Update Expense
# ======================================

def update_expense(expense_id,
                   category,
                   amount,
                   date,
                   description):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE expenses
        SET
            category=?,
            amount=?,
            date=?,
            description=?
        WHERE id=?
    """, (
        category,
        amount,
        date,
        description,
        expense_id
    ))

    conn.commit()
    conn.close()


# ======================================
# Search Expense
# ======================================

def search_expense(text):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT *
        FROM expenses

        WHERE
            LOWER(category) LIKE LOWER(?)

            OR

            LOWER(description) LIKE LOWER(?)

        ORDER BY id
    """,
    (
        '%' + text + '%',
        '%' + text + '%'
    ))

    expenses = cursor.fetchall()

    conn.close()

    return expenses


# ======================================
# Monthly Report
# ======================================
def get_report():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            IFNULL(SUM(amount),0),
            IFNULL(MAX(amount),0),
            IFNULL(MIN(amount),0),
            COUNT(*)
        FROM expenses
    """)

    report = cursor.fetchone()

    conn.close()

    return report


# ======================================
# Total Expense
# ======================================

def get_total_expense():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT SUM(amount) FROM expenses")

    total = cursor.fetchone()[0]

    conn.close()

    return total if total else 0


# ======================================
# Total Records
# ======================================

def get_total_records():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM expenses")

    count = cursor.fetchone()[0]

    conn.close()

    return count


# ======================================
# Pie Chart Data
# ======================================

def category_summary():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            TRIM(LOWER(category)),
            SUM(amount)
        FROM expenses
        GROUP BY TRIM(LOWER(category))
        ORDER BY SUM(amount) DESC
    """)

    data = cursor.fetchall()

    conn.close()

    return data


# ======================================
# Test
# ======================================

if __name__ == "__main__":

    create_database()

    print("\nDatabase Path:")
    print(DB_PATH)

    print("\nExpenses:")
    print(view_expenses())

    print("\nCategory Summary:")
    print(category_summary())

    print("\nTotal Expense:")
    print(get_total_expense())

    print("\nTotal Records:")
    print(get_total_records())


def filter_by_month(month):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT *
        FROM expenses
        WHERE strftime('%m', date)=?
        ORDER BY date
    """,(month,))

    expenses = cursor.fetchall()

    conn.close()

    return expenses


def filter_by_date(from_date, to_date):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT *
        FROM expenses
        WHERE date BETWEEN ? AND ?
        ORDER BY date
    """,
    (
        from_date,
        to_date
    ))

    expenses = cursor.fetchall()

    conn.close()

    return expenses



def sort_expenses(sort_type):

    conn = get_connection()
    cursor = conn.cursor()

    if sort_type == "Amount Low to High":

        query = """
            SELECT *
            FROM expenses
            ORDER BY amount ASC
        """

    elif sort_type == "Amount High to Low":

        query = """
            SELECT *
            FROM expenses
            ORDER BY amount DESC
        """

    elif sort_type == "Newest":

        query = """
            SELECT *
            FROM expenses
            ORDER BY date DESC
        """

    elif sort_type == "Oldest":

        query = """
            SELECT *
            FROM expenses
            ORDER BY date ASC
        """

    elif sort_type == "Category":

        query = """
            SELECT *
            FROM expenses
            ORDER BY category ASC
        """

    else:

        query = """
            SELECT *
            FROM expenses
            ORDER BY id
        """

    cursor.execute(query)

    expenses = cursor.fetchall()

    conn.close()

    return expenses


def get_statistics():

    conn = get_connection()      # or sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            COUNT(*),
            IFNULL(SUM(amount),0),
            IFNULL(MAX(amount),0),
            IFNULL(MIN(amount),0),
            IFNULL(AVG(amount),0)
        FROM expenses
    """)

    stats = cursor.fetchone()

    conn.close()

    return stats


def monthly_expense_summary():

    conn = sqlite3.connect(DB_PATH)      # or expense.db
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            substr(date,1,7) AS month,
            SUM(amount)
        FROM expenses
        GROUP BY month
        ORDER BY month
    """)

    data = cursor.fetchall()

    conn.close()

    return data 