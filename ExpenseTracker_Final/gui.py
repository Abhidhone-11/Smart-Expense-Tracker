import csv
import tkinter as tk
from tkinter import ttk, messagebox
import matplotlib.pyplot as plt
from tkcalendar import DateEntry
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle
from reportlab.lib import colors
import shutil
from database import get_statistics
from database import monthly_expense_summary
import os
import shutil
import os
import sys
import tkinter as tk
from tkinter import ttk, messagebox
dark = False

from database import (
    create_database,
    add_expense,
    view_expenses,
    update_expense,
    delete_expense,
    search_expense,
    get_total_expense,
    get_total_records,
    category_summary,
    get_report,
    filter_by_month,
    filter_by_date,
    sort_expenses
)

# ==============================
# Initialize Database
# ==============================

create_database()

selected_id = None

# ==============================
# Main Window
# ==============================
# ==============================
# Resource Path
# ==============================



def resource_path(relative_path):

    try:
        base_path = sys._MEIPASS
    except AttributeError:
        base_path = os.path.dirname(
            os.path.abspath(__file__)
        )

    return os.path.join(
        base_path,
        relative_path
    )


# ==============================
# Main Window
# ==============================

root = tk.Tk()

root.title("Smart Expense Tracker v1.0")

# Application icon
icon_path = resource_path(
    os.path.join("assets", "expense_logo.ico")
)

try:
    root.iconbitmap(icon_path)
except Exception as e:
    print("Icon error:", e)

if os.path.exists(icon_path):
    try:
        root.iconbitmap(icon_path)
    except tk.TclError:
        pass

root.title(f"{"Smart Expense Tracker"} v{1.0}")
window_width = 1500
window_height = 800

screen_width = root.winfo_screenwidth()
screen_height = root.winfo_screenheight()


x = (screen_width // 2) - (window_width // 2)
y = (screen_height // 2) - (window_height // 2)

root.geometry(f"{window_width}x{window_height}+{x}+{y}")
root.resizable(False, False)

# ==============================
# Frames
# ==============================

title_frame = tk.Frame(root)
title_frame.pack(pady=10)

dashboard_frame = tk.Frame(root)
dashboard_frame.pack(pady=5)

input_frame = tk.Frame(root)
input_frame.pack(pady=10)

button_frame = tk.Frame(root)
button_frame.pack(pady=10)

search_frame = tk.Frame(root)
search_frame.pack(pady=10)

table_frame = tk.Frame(root)
table_frame.pack(fill="both", expand=True, padx=10, pady=10)



# ==============================
# Dashboard Labels
# ==============================

record_label = tk.Label(
    dashboard_frame,
    text="Total Records : 0",
    font=("Arial", 11, "bold")
)

record_label.grid(row=0, column=0, padx=20)

total_label = tk.Label(
    dashboard_frame,
    text="Total Expense : ₹ 0.00",
    font=("Arial", 11, "bold"),
    fg="blue"
)

total_label.grid(row=0, column=1, padx=20)

# ==============================
# Functions
# ==============================

def update_dashboard():

    records, total, highest, lowest, average = get_statistics()

    record_label.config(
        text=f"Total Records : {records}"
    )

    total_label.config(
        text=f"Total Expense : ₹ {total:.2f}"
    )

    highest_label.config(
        text=f"Highest : ₹ {highest:.2f}"
    )

    lowest_label.config(
        text=f"Lowest : ₹ {lowest:.2f}"
    )

    average_label.config(
        text=f"Average : ₹ {average:.2f}"
    )

def clear_entries(reset_id=True):

    global selected_id

    if reset_id:
        selected_id = None

    category_entry.delete(0, tk.END)
    amount_entry.delete(0, tk.END)
    date_entry.delete(0, tk.END)
    description_entry.delete(0, tk.END)

    category_entry.focus()
    category_entry.focus()


def load_expenses():

    tree.delete(*tree.get_children())

    expenses = view_expenses()

    for expense in expenses:

        tree.insert(
            "",
            tk.END,
            values=(
                expense[0],
                expense[1],
                f"{expense[2]:.2f}",
                expense[3],
                expense[4]
            )
        )

    update_dashboard()


def save_expense():

    category = category_entry.get().strip().title()

    if category == "":
        messagebox.showerror(
            "Error",
            "Category cannot be empty."
        )
        return

    try:
        amount = float(amount_entry.get())

        if amount <= 0:
            raise ValueError

    except ValueError:

        messagebox.showerror(
            "Error",
            "Enter a valid amount."
        )
        return

    date = date_entry.get().strip()
    description = description_entry.get().strip()

    add_expense(
        category,
        amount,
        date,
        description
    )

    messagebox.showinfo(
        "Success",
        "Expense Added Successfully!"
    )

    load_expenses()
    check_budget()
    clear_entries()


def select_item(event):

    global selected_id

    selected = tree.focus()

    if not selected:
        return

    values = tree.item(selected)["values"]

    if len(values) == 0:
        return
    selected_id = int(values[0])

    clear_entries(False)

    category_entry.insert(0, values[1])
    amount_entry.insert(0, values[2])
    date_entry.insert(0, values[3])
    description_entry.insert(0, values[4])


def update_selected():

    global selected_id

    if selected_id is None:

        messagebox.showerror(
            "Error",
            "Please select an expense."
        )

        return

    try:

        amount = float(amount_entry.get())

    except ValueError:

        messagebox.showerror(
            "Error",
            "Invalid Amount."
        )

        return

    update_expense(
        selected_id,
        category_entry.get().strip().title(),
        amount,
        date_entry.get().strip(),
        description_entry.get().strip()
    )

    messagebox.showinfo(
        "Success",
        "Expense Updated Successfully!"
    )

    load_expenses()
    clear_entries()


def delete_selected():

    global selected_id

    if selected_id is None:

        messagebox.showerror(
            "Error",
            "Please select an expense."
        )

        return

    answer = messagebox.askyesno(
        "Delete",
        "Delete selected expense?"
    )

    if answer:

        delete_expense(selected_id)

        messagebox.showinfo(
            "Deleted",
            "Expense Deleted Successfully!"
        )

        load_expenses()
        clear_entries()

def search_selected():

    text = search_entry.get().strip()

    expenses = search_expense(text)

    tree.delete(*tree.get_children())

    for expense in expenses:

        tree.insert(
            "",
            tk.END,
            values=(
                expense[0],
                expense[1],
                f"{expense[2]:.2f}",
                expense[3],
                expense[4]
            )
        )

def show_pie_chart():

    data = category_summary()

    print("Pie Data:", data)

    if not data:

        messagebox.showerror(
            "Error",
            "No data available."
        )

        return

    categories = [row[0] for row in data]
    amounts = [row[1] for row in data]

    plt.figure(figsize=(7,7))

    plt.pie(
        amounts,
        labels=categories,
        autopct="%1.1f%%",
        startangle=90
    )

    plt.title("Expense Distribution")

    plt.axis("equal")

    plt.show()

def show_bar_chart():

    data = category_summary()

    if not data:
        messagebox.showerror(
            "Error",
            "No data available."
        )
        return

    categories = [row[0] for row in data]
    amounts = [row[1] for row in data]

    plt.figure(figsize=(8, 5))

    plt.bar(
        categories,
        amounts
    )

    plt.title("Expense by Category")
    plt.xlabel("Category")
    plt.ylabel("Amount (₹)")

    plt.tight_layout()

    plt.show()

def export_csv():

    expenses = view_expenses()

    if not expenses:
        messagebox.showerror(
            "Error",
            "No expenses found."
        )
        return

    with open(
        "expenses.csv",
        "w",
        newline=""
    ) as file:

        writer = csv.writer(file)

        writer.writerow([
            "ID",
            "Category",
            "Amount",
            "Date",
            "Description"
        ])

        writer.writerows(expenses)

    messagebox.showinfo(
        "Success",
        "Data exported to expenses.csv"
    )

def export_pdf():

    expenses = view_expenses()

    if len(expenses) == 0:
        messagebox.showerror(
            "Error",
            "No expenses available."
        )
        return

    pdf = SimpleDocTemplate("Expense_Report.pdf")

    data = [
        ["ID","Category","Amount","Date","Description"]
    ]

    for expense in expenses:

        data.append([
            expense[0],
            expense[1],
            expense[2],
            expense[3],
            expense[4]
        ])

    table = Table(data)

    table.setStyle(TableStyle([

        ("BACKGROUND",(0,0),(-1,0),colors.darkblue),

        ("TEXTCOLOR",(0,0),(-1,0),colors.white),

        ("GRID",(0,0),(-1,-1),1,colors.black),

        ("BACKGROUND",(0,1),(-1,-1),colors.beige),

        ("ALIGN",(0,0),(-1,-1),"CENTER"),

        ("BOTTOMPADDING",(0,0),(-1,0),10)

    ]))

    pdf.build([table])

    messagebox.showinfo(
        "Success",
        "Expense_Report.pdf Created Successfully!"
    )

def monthly_report():

    report = get_report()

    total = report[0]
    highest = report[1]
    lowest = report[2]
    records = report[3]

    messagebox.showinfo(
        "Monthly Report",

        f"""
Total Expense : ₹ {total:.2f}

Highest Expense : ₹ {highest:.2f}

Lowest Expense : ₹ {lowest:.2f}

Total Records : {records}
"""
    )


def filter_month():

    month = month_box.get()

    if month == "":
        messagebox.showerror(
            "Error",
            "Select a month."
        )
        return

    expenses = filter_by_month(month)

    tree.delete(*tree.get_children())

    for expense in expenses:

        tree.insert(
            "",
            tk.END,
            values=expense
        )

def check_budget():

    budget = budget_entry.get().strip()

    if budget == "":
        return

    try:
        budget = float(budget)

    except ValueError:

        messagebox.showerror(
            "Error",
            "Invalid Budget"
        )

        return

    total = get_total_expense()

    if total > budget:

        messagebox.showwarning(

            "Budget Alert",

            f"""
Budget Exceeded!

Budget : ₹{budget:.2f}

Current Expense : ₹{total:.2f}
"""
        )

def backup_database():

    shutil.copy(
        "expense.db",
        "expense_backup.db"
    )

    messagebox.showinfo(
        "Success",
        "Backup Created Successfully!"
    )


def toggle_theme():

    global dark

    if dark:

        root.configure(bg="SystemButtonFace")

        dark = False

    else:

        root.configure(bg="#2E2E2E")

        dark = True


def about():

    messagebox.showinfo(

        "About",

        """
Smart Expense Tracker

Version : 1.0

Developed By

Abhishek

Python + Tkinter + SQLite
"""
    )


def statistics():

    total = get_total_expense()
    records = get_total_records()

    report = get_report()

    messagebox.showinfo(

        "Statistics",

f"""
Total Records : {records}

Total Expense : ₹{total:.2f}

Highest Expense : ₹{report[1]:.2f}

Lowest Expense : ₹{report[2]:.2f}
"""
    )


def filter_dates():

    expenses = filter_by_date(
        from_date.get(),
        to_date.get()
    )

    tree.delete(*tree.get_children())

    for expense in expenses:

        tree.insert(
            "",
            tk.END,
            values=(
                expense[0],
                expense[1],
                f"{expense[2]:.2f}",
                expense[3],
                expense[4]
            )
        )

def sort_selected():

    option = sort_box.get()

    expenses = sort_expenses(option)

    tree.delete(*tree.get_children())

    for expense in expenses:

        tree.insert(
            "",
            tk.END,
            values=(
                expense[0],
                expense[1],
                f"{expense[2]:.2f}",
                expense[3],
                expense[4]
            )
        )

def show_line_chart():

    data = monthly_expense_summary()

    if not data:
        messagebox.showerror(
            "Error",
            "No data available."
        )
        return

    months = [row[0] for row in data]
    amounts = [row[1] for row in data]

    plt.figure(figsize=(8,5))

    plt.plot(
        months,
        amounts,
        marker="o",
        linewidth=2
    )

    plt.title("Monthly Expense Trend")
    plt.xlabel("Month")
    plt.ylabel("Expense (₹)")
    plt.grid(True)

    plt.tight_layout()

    plt.show()

def restore_database():

    if not os.path.exists("expense_backup.db"):
        messagebox.showerror(
            "Error",
            "Backup file not found."
        )
        return

    answer = messagebox.askyesno(
        "Restore Database",
        "Restore the database from backup?\n\n"
        "Current data will be replaced."
    )

    if not answer:
        return

    try:
        shutil.copy(
            "expense_backup.db",
            "expense.db"
        )

        messagebox.showinfo(
            "Success",
            "Database restored successfully!"
        )

        load_expenses()

    except Exception as e:

        messagebox.showerror(
            "Error",
            f"Restore failed:\n{e}"
        )

def open_settings():

    settings_window = tk.Toplevel(root)

    settings_window.title("Settings")
    settings_window.geometry("350x250")
    settings_window.resizable(False, False)

    tk.Label(
        settings_window,
        text="SETTINGS",
        font=("Arial", 16, "bold")
    ).pack(pady=15)

    # Currency
    tk.Label(
        settings_window,
        text="Currency"
    ).pack()

    currency_box = ttk.Combobox(
        settings_window,
        values=["₹", "$", "€", "£"],
        state="readonly",
        width=15
    )

    currency_box.set("₹")
    currency_box.pack(pady=5)

    # Theme
    tk.Label(
        settings_window,
        text="Theme"
    ).pack(pady=(10, 0))

    theme_box = ttk.Combobox(
        settings_window,
        values=["Light", "Dark"],
        state="readonly",
        width=15
    )

    theme_box.set("Light")
    theme_box.pack(pady=5)

    def save_settings():

        currency = currency_box.get()
        theme = theme_box.get()

        messagebox.showinfo(
            "Settings Saved",
            f"Currency: {currency}\n"
            f"Theme: {theme}"
        )

        settings_window.destroy()

    tk.Button(
        settings_window,
        text="Save",
        width=15,
        bg="green",
        fg="white",
        command=save_settings
    ).pack(pady=20)



# ==================================
# Title
# ==================================

title = tk.Label(
    title_frame,
    text="SMART EXPENSE TRACKER",
    font=("Arial",20,"bold")
)

title.pack()


# ==================================
# Input Fields
# ==================================

tk.Label(
    input_frame,
    text="Category"
).grid(row=0,column=0,padx=10,pady=5)

category_entry = ttk.Combobox(
    input_frame,
    width=28,
    state="readonly"
)

category_entry["values"] = (
    "Food",
    "Travel",
    "Shopping",
    "Medical",
    "Education",
    "Entertainment",
    "Bills",
    "Fuel",
    "Other"
)

category_entry.grid(row=0, column=1, padx=10)


tk.Label(
    input_frame,
    text="Amount"
).grid(row=1,column=0,padx=10,pady=5)

amount_entry = tk.Entry(
    input_frame,
    width=30
)

amount_entry.grid(row=1,column=1,padx=10)


tk.Label(
    input_frame,
    text="Date"
).grid(row=2,column=0,padx=10,pady=5)

date_entry = DateEntry(
    input_frame,
    width=27,
    date_pattern="yyyy-mm-dd"
)

date_entry.grid(
    row=2,
    column=1,
    padx=10
)

tk.Label(
    input_frame,
    text="Description"
).grid(row=3,column=0,padx=10,pady=5)

description_entry = tk.Entry(
    input_frame,
    width=30
)

description_entry.grid(row=3,column=1,padx=10)

tk.Label(
    dashboard_frame,
    text="Budget (₹)"
).grid(row=1,column=0,pady=10)

budget_entry = tk.Entry(
    dashboard_frame,
    width=15
)

budget_entry.grid(row=1,column=1)


highest_label = tk.Label(
    dashboard_frame,
    text="Highest : ₹0",
    fg="green",
    font=("Arial",10,"bold")
)

highest_label.grid(row=1,column=0,pady=5)

lowest_label = tk.Label(
    dashboard_frame,
    text="Lowest : ₹0",
    fg="red",
    font=("Arial",10,"bold")
)

lowest_label.grid(row=1,column=1,pady=5)

average_label = tk.Label(
    dashboard_frame,
    text="Average : ₹0",
    fg="purple",
    font=("Arial",10,"bold")
)

average_label.grid(row=1,column=2,pady=5)

# ==================================
# Buttons
# ==================================

tk.Button(
    button_frame,
    text="Add",
    bg="green",
    fg="white",
    width=12,
    command=save_expense
).grid(row=0,column=0,padx=5)

tk.Button(
    button_frame,
    text="Update",
    bg="orange",
    width=12,
    command=update_selected
).grid(row=0,column=1,padx=5)

tk.Button(
    button_frame,
    text="Delete",
    bg="red",
    fg="white",
    width=12,
    command=delete_selected
).grid(row=0,column=2,padx=5)

tk.Button(
    button_frame,
    text="Refresh",
    width=12,
    command=load_expenses
).grid(row=0,column=3,padx=5)

tk.Button(
    button_frame,
    text="Clear",
    width=12,
    command=clear_entries
).grid(row=0,column=4,padx=5)

tk.Button(
    button_frame,
    text="Pie Chart",
    width=12,
    bg="blue",
    fg="white",
    command=show_pie_chart
).grid(row=0,column=5,padx=5)

tk.Button(
    button_frame,
    text="Bar Chart",
    width=12,
    bg="purple",
    fg="white",
    command=show_bar_chart
).grid(row=0, column=6, padx=5)

tk.Button(
    button_frame,
    text="Export CSV",
    width=12,
    bg="darkgreen",
    fg="white",
    command=export_csv
).grid(row=0, column=7, padx=5)

tk.Button(
    button_frame,
    text="Report",
    bg="brown",
    fg="white",
    width=12,
    command=monthly_report
).grid(row=0,column=8,padx=5)

tk.Button(
    search_frame,
    text="Filter",
    bg="orange",
    width=10,
    command=filter_month
).grid(row=1,column=2,padx=5)


tk.Button(
    button_frame,
    text="Export PDF",
    bg="brown",
    fg="white",
    width=12,
    command=export_pdf
).grid(row=0,column=8,padx=5)


tk.Button(
    button_frame,
    text="Backup",
    width=12,
    bg="gray",
    fg="white",
    command=backup_database
).grid(row=0,column=9,padx=5)

tk.Button(
    button_frame,
    text="Dark Mode",
    width=12,
    command=toggle_theme
).grid(row=0,column=10,padx=5)


tk.Button(
    button_frame,
    text="About",
    width=12,
    command=about
).grid(row=0,column=11,padx=5)



tk.Button(
    button_frame,
    text="Statistics",
    width=12,
    command=statistics
).grid(row=0,column=12,padx=5)


tk.Button(
    search_frame,
    text="Filter Dates",
    bg="orange",
    width=12,
    command=filter_dates
).grid(row=1,column=4,padx=5)


tk.Button(
    search_frame,
    text="Sort",
    bg="steelblue",
    fg="white",
    width=10,
    command=sort_selected
).grid(
    row=2,
    column=2,
    padx=5
)

tk.Button(
    button_frame,
    text="Line Chart",
    width=12,
    bg="darkcyan",
    fg="white",
    command=show_line_chart
).grid(row=0,column=13,padx=5)

tk.Button(
    button_frame,
    text="Restore",
    width=12,
    bg="purple",
    fg="white",
    command=restore_database
).grid(
    row=0,
    column=10,
    padx=5
)

tk.Button(
    button_frame,
    text="Settings",
    width=12,
    command=open_settings
).grid(
    row=0,
    column=11,
    padx=5
)

# ==================================
# Search
# ==================================

tk.Label(
    search_frame,
    text="Search"
).grid(row=0,column=0,padx=10)

search_entry = tk.Entry(
    search_frame,
    width=30
)

search_entry.grid(row=0,column=1,padx=10)

tk.Button(
    search_frame,
    text="Search",
    command=search_selected
).grid(row=0,column=2,padx=5)

tk.Button(
    search_frame,
    text="Show All",
    command=load_expenses
).grid(row=0,column=3,padx=5)



tk.Label(
    search_frame,
    text="Month"
).grid(row=1,column=0,padx=5,pady=10)

month_box = ttk.Combobox(
    search_frame,
    width=10,
    state="readonly"
)

month_box["values"]=(
    "01","02","03","04","05","06",
    "07","08","09","10","11","12"
)

month_box.grid(
    row=1,
    column=1,
    padx=5
)

tk.Label(
    search_frame,
    text="From"
).grid(row=1,column=0,padx=5,pady=5)

from_date = DateEntry(
    search_frame,
    width=12,
    date_pattern="yyyy-mm-dd"
)

from_date.grid(row=1,column=1,padx=5)


tk.Label(
    search_frame,
    text="To"
).grid(row=1,column=2,padx=5,pady=5)

to_date = DateEntry(
    search_frame,
    width=12,
    date_pattern="yyyy-mm-dd"
)

to_date.grid(row=1,column=3,padx=5)

tk.Label(
    search_frame,
    text="Sort By"
).grid(
    row=2,
    column=0,
    padx=5,
    pady=5
)

sort_box = ttk.Combobox(
    search_frame,
    width=22,
    state="readonly"
)

sort_box["values"] = (

    "Amount Low to High",

    "Amount High to Low",

    "Newest",

    "Oldest",

    "Category"

)

sort_box.grid(
    row=2,
    column=1,
    padx=5
)

# ==================================
# Table
# ==================================

style = ttk.Style()

print(style.theme_names())
style.theme_use("clam")

style.configure(
    "TButton",
    font=("Arial",10,"bold"),
    padding=8
)

style.configure(
    "Treeview",
    rowheight=30,
    font=("Arial",10)
)

style.configure(
    "Treeview.Heading",
    font=("Arial",11,"bold")
)

status = tk.Label(
    root,
    text="Ready",
    bd=1,
    relief="sunken",
    anchor="w"
)

status.pack(
    side="bottom",
    fill="x"
)

status.config(
    text="Expense Added Successfully"
)

status.config(
    text="Expense Deleted"
)

status.config(
    text="Expense Updated"
)


tree = ttk.Treeview(
    table_frame,
    columns=(
        "ID",
        "Category",
        "Amount",
        "Date",
        "Description"
    ),
    show="headings"
)

tree.heading("ID",text="ID")
tree.heading("Category",text="Category")
tree.heading("Amount",text="Amount")
tree.heading("Date",text="Date")
tree.heading("Description",text="Description")

tree.column("ID",width=60,anchor="center")
tree.column("Category",width=180)
tree.column("Amount",width=120,anchor="center")
tree.column("Date",width=120,anchor="center")
tree.column("Description",width=350)

scrollbar = ttk.Scrollbar(
    table_frame,
    orient="vertical",
    command=tree.yview
)

tree.configure(
    yscrollcommand=scrollbar.set
)

scrollbar.pack(
    side="right",
    fill="y"
)

tree.pack(
    side="left",
    fill="both",
    expand=True
)

tree.bind(
    "<<TreeviewSelect>>",
    select_item
)

root.bind("<Control-s>",lambda e:save_expense())

root.bind("<Control-r>",lambda e:load_expenses())

root.bind("<Delete>",lambda e:delete_selected())


footer = tk.Label(
    root,
    text="Developed by Abhishek | Smart Expense Tracker v1.0",
    bd=1,
    relief="sunken",
    anchor="center"
)

footer.pack(side="bottom", fill="x")



load_expenses()

root.mainloop()