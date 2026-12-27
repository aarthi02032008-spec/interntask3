# Personal Expense Tracker with CSV

## Project Description

The Personal Expense Tracker is a menu-driven Python application that helps users manage their daily expenses. The program stores expense records in a CSV file, allowing data to persist even after the program is closed.

Users can add new expenses, view all expenses, filter records by category or month, and generate a summary report showing total spending by category, the grand total, and the highest expense.

---

## Features

- Add new expenses
- Store data in a CSV file
- View all expense records
- Filter expenses by category
- Filter expenses by month
- Display category-wise expense summary
- Display grand total
- Show the highest expense
- Date validation
- Amount validation
- Menu-driven interface

---

## Technologies Used

- Python 3
- CSV Module
- datetime Module
- collections.defaultdict

---

## Project Structure

```text
expense_tracker/
│── expense_tracker.py
│── expenses.csv
└── README.md
```

---

## How to Run

1. Clone the repository.

```bash
git clone <repository-url>
```

2. Open the project folder.

```bash
cd expense_tracker
```

3. Run the program.

```bash
python expense_tracker.py
```

---

## Menu

```text
1. Add Expense
2. View All Expenses
3. Filter by Category
4. Filter by Month
5. Summary
6. Exit
```

---

## Sample CSV Data

```csv
date,category,description,amount
2026-12-01,Food,Lunch,120
2026-12-02,Travel,Bus Ticket,50
2026-12-03,Study,Notebook,200
```

---

## Learning Outcomes

- CSV file handling
- Reading and writing CSV files
- Input validation
- Date validation
- File handling
- Dictionaries
- Menu-driven programming
- Data summarization

---

========== Expense Tracker ==========
1. Add Expense
2. View All Expenses
3. Filter by Category
4. Filter by Month
5. Summary
6. Exit

Enter your choice: 5

===== Expense Summary =====

Food           : ₹510.00
Travel         : ₹360.00
Study          : ₹770.00
Bills          : ₹499.00
Fun            : ₹600.00

---------------------------
Grand Total : ₹2739.00

Biggest Expense
{'date': '2026-11-10',
 'category': 'Study',
 'description': 'Python Book',
 'amount': '650'}
