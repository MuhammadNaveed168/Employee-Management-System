# Employee Management System (MySQL CRUD)

A clean, desktop-based Employee Management System built using **Python**, **Tkinter GUI**, and **MySQL Database**. This application provides a complete Graphical User Interface (GUI) to perform Create, Read, Update, and Delete (CRUD) operations on employee records, validate user inputs, calculate total monthly payroll, and export data directly to CSV format.

---

## 🚀 Features

- **Full CRUD Operations**: 
  - **Add**: Register new employees with unique IDs.
  - **Read/Fetch**: View all employees in an interactive data table (`Treeview`).
  - **Update**: Modify existing employee records easily.
  - **Delete**: Remove employee records with confirmation popups.
- **Search Functionality**: Quickly search for any employee using their unique Employee ID.
- **Input Validation & Safety**: 
  - Prevents duplicate Employee IDs.
  - Validates required fields and numeric inputs (e.g., ID and Salary).
- **Payroll Calculation**: Calculate total combined salary/payroll for all active employees with a single click.
- **CSV Export**: Export current database records to a CSV file (`payroll_export.csv`) for reporting and auditing.

---

## 🛠️ Tech Stack

- **Language**: Python 3.x
- **GUI Framework**: Tkinter / `ttk`
- **Database**: MySQL Server
- **Database Connector**: `mysql-connector-python`

---

## 📁 Project Structure

```text
Employee Management System/
│
├── main.py          # Application entry point & Tkinter GUI layout
├── database.py      # MySQL connection & database query logic
├── helpers.py       # Utility functions (Input validation & CSV export)
└── README.md        # Project documentation
