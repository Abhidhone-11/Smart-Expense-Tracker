# Smart Expense Tracker

A desktop application developed using Python, Tkinter, and SQLite to manage daily expenses.

## Features

- Add Expense
- Update Expense
- Delete Expense
- Search Expense
- Dashboard
- Pie Chart
- Bar Chart
- Monthly Report
- Export CSV
- Export PDF
- Budget Alert
- Login System
- Backup Database

## Technologies Used

- Python
- Tkinter
- SQLite
- Matplotlib
- ReportLab
- tkcalendar

## How to Run

1. Install dependencies

pip install matplotlib reportlab tkcalendar

2. Run

python login.py

## Project Structure

ExpenseTracker/
│── gui.py
│── login.py
│── database.py
│── expense.db
│── README.md

## Author

# Smart Expense Tracker

A desktop-based expense management application developed using Python and Tkinter.

## Project Overview

Smart Expense Tracker helps users manage their daily expenses through a simple graphical interface.

Users can add, update, delete, search, and analyze their expenses. The application stores all expense information using SQLite.

## Features

- Add expenses
- Update expenses
- Delete expenses
- Search expenses by category
- View all expenses
- Total expense calculation
- Total record count
- Highest expense
- Lowest expense
- Average expense
- Pie chart
- Bar chart
- Line chart
- CSV export
- PDF export
- Database backup and restore
- Persistent SQLite database
- Windows executable (.exe)

## Technologies Used

- Python
- Tkinter
- SQLite
- Matplotlib
- PyInstaller
- CSV
- ReportLab

## Database

The application uses SQLite to store expense information.

### Expenses Table

| Column | Description |
|---|---|
| id | Unique expense ID |
| category | Expense category |
| amount | Expense amount |
| date | Expense date |
| description | Expense details |

## Application Flow

```text
User
  ↓
Tkinter GUI
  ↓
Python Functions
  ↓
SQLite Database
  ↓
expense.db


ExpenseTracker
│
├── gui.py
├── database.py
├── expense.db
├── assets
│   └── expense_logo.ico
├── dist
│   ├── gui.exe
│   └── expense.db
└── README.md

how to run 

install
pip install matplotlib reportlab

run
python gui.py


Using EXE

Open the dist folder and run:

gui.exe