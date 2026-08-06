import tkinter as tk
from tkinter import messagebox, ttk
from database import Database
from helpers import export_to_csv, validate_inputs


class EmployeeCRUDApp:

    def __init__(self, root):
        self.root = root
        self.root.title("Employee Management System (MySQL CRUD)")
        self.root.geometry("900x550")
        self.root.resizable(False, False)

        # Initialize Database Manager
        self.db = Database()

        # Input Variables
        self.var_id = tk.StringVar()
        self.var_name = tk.StringVar()
        self.var_department = tk.StringVar()
        self.var_designation = tk.StringVar()
        self.var_salary = tk.StringVar()
        self.var_search = tk.StringVar()

        # Build UI Components
        self.create_widgets()

        # Refresh Data on Startup
        if self.db.conn:
            self.fetch_data()
        else:
            messagebox.showerror(
                "Database Error",
                "Could not connect to MySQL server! Please check database credentials/connection.",
            )

    def create_widgets(self):
        # Header Title
        title = tk.Label(
            self.root,
            text="EMPLOYEE MANAGEMENT SYSTEM (CRUD FORM)",
            font=("Arial", 16, "bold"),
            bg="#2c3e50",
            fg="white",
            pady=10,
        )
        title.pack(fill=tk.X)

        # Left Input Form Frame
        form_frame = tk.LabelFrame(
            self.root,
            text="Employee Details",
            font=("Arial", 11, "bold"),
            padx=15,
            pady=15,
        )
        form_frame.place(x=20, y=60, width=320, height=380)

        fields = [
            ("Employee ID:", self.var_id),
            ("Name:", self.var_name),
            ("Department:", self.var_department),
            ("Designation:", self.var_designation),
            ("Salary:", self.var_salary),
        ]

        for i, (label_text, var) in enumerate(fields):
            tk.Label(
                form_frame, text=label_text, font=("Arial", 10, "bold" if i == 0 else "normal")
            ).grid(row=i, column=0, sticky="w", pady=5)
            entry = tk.Entry(form_frame, textvariable=var, font=("Arial", 10))
            if i == 0:
                entry.config(bg="lightyellow")
            entry.grid(row=i, column=1, pady=5)

        # Action Buttons
        btn_frame = tk.Frame(form_frame)
        btn_frame.grid(row=5, column=0, columnspan=2, pady=15)

        tk.Button(
            btn_frame,
            text="Add",
            width=8,
            bg="#27ae60",
            fg="white",
            command=self.add_employee,
        ).grid(row=0, column=0, padx=2)
        tk.Button(
            btn_frame,
            text="Update",
            width=8,
            bg="#2980b9",
            fg="white",
            command=self.update_employee,
        ).grid(row=0, column=1, padx=2)
        tk.Button(
            btn_frame,
            text="Delete",
            width=8,
            bg="#c0392b",
            fg="white",
            command=self.delete_employee,
        ).grid(row=0, column=2, padx=2)
        tk.Button(
            btn_frame,
            text="Clear",
            width=26,
            bg="#7f8c8d",
            fg="white",
            command=self.clear_fields,
        ).grid(row=1, column=0, columnspan=3, pady=5)

        # Right Display Frame (Search & Table)
        table_frame = tk.Frame(self.root)
        table_frame.place(x=360, y=60, width=520, height=430)

        # Search Bar
        search_frame = tk.Frame(table_frame)
        search_frame.pack(fill=tk.X, pady=(0, 10))

        tk.Label(search_frame, text="Search ID:", font=("Arial", 10)).pack(
            side=tk.LEFT, padx=5
        )
        tk.Entry(
            search_frame, textvariable=self.var_search, font=("Arial", 10)
        ).pack(side=tk.LEFT, padx=5)
        tk.Button(
            search_frame, text="Search", command=self.search_employee
        ).pack(side=tk.LEFT, padx=2)
        tk.Button(
            search_frame, text="Show All", command=self.fetch_data
        ).pack(side=tk.LEFT, padx=2)

        # Treeview Table View
        scroll_y = tk.Scrollbar(table_frame, orient=tk.VERTICAL)
        self.emp_table = ttk.Treeview(
            table_frame,
            columns=("id", "name", "department", "designation", "salary"),
            yscrollcommand=scroll_y.set,
        )
        scroll_y.pack(side=tk.RIGHT, fill=tk.Y)
        scroll_y.config(command=self.emp_table.yview)

        self.emp_table.heading("id", text="ID")
        self.emp_table.heading("name", text="Name")
        self.emp_table.heading("department", text="Dept")
        self.emp_table.heading("designation", text="Designation")
        self.emp_table.heading("salary", text="Salary")

        self.emp_table["show"] = "headings"
        self.emp_table.column("id", width=40)
        self.emp_table.column("name", width=110)
        self.emp_table.column("department", width=90)
        self.emp_table.column("designation", width=110)
        self.emp_table.column("salary", width=80)

        self.emp_table.pack(fill=tk.BOTH, expand=1)
        self.emp_table.bind("<ButtonRelease-1>", self.get_cursor_data)

        # Bottom Reports Bar
        bottom_frame = tk.Frame(self.root)
        bottom_frame.place(x=20, y=450, width=860, height=50)

        tk.Button(
            bottom_frame,
            text="Calculate Total Payroll",
            bg="#f39c12",
            fg="white",
            command=self.calculate_payroll,
        ).pack(side=tk.LEFT, padx=10)
        tk.Button(
            bottom_frame,
            text="Export to CSV",
            bg="#0f0ca1",
            fg="white",
            command=self.export_csv,
        ).pack(side=tk.LEFT, padx=10)

    # Controller Methods
    def add_employee(self):
        is_valid, msg = validate_inputs(
            self.var_id.get(), self.var_name.get(), self.var_salary.get()
        )
        if not is_valid:
            messagebox.showerror("Validation Error", msg)
            return

        emp_id = int(self.var_id.get())
        if self.db.check_id_exists(emp_id):
            messagebox.showerror(
                "Duplicate Error",
                f"Employee ID {emp_id} already exists! Please enter a unique ID.",
            )
            return

        sal = float(self.var_salary.get() or 0.0)
        self.db.add_employee(
            emp_id,
            self.var_name.get().strip(),
            self.var_department.get().strip(),
            self.var_designation.get().strip(),
            sal,
        )

        self.fetch_data()
        self.clear_fields()
        messagebox.showinfo("Success", "Employee added successfully!")

    def fetch_data(self):
        rows = self.db.fetch_all()
        self.emp_table.delete(*self.emp_table.get_children())
        for row in rows:
            self.emp_table.insert("", tk.END, values=row)

    def clear_fields(self):
        self.var_id.set("")
        self.var_name.set("")
        self.var_department.set("")
        self.var_designation.set("")
        self.var_salary.set("")

    def get_cursor_data(self, ev):
        cursor_row = self.emp_table.focus()
        content = self.emp_table.item(cursor_row)
        row = content["values"]

        if row:
            self.var_id.set(row[0])
            self.var_name.set(row[1])
            self.var_department.set(row[2])
            self.var_designation.set(row[3])
            self.var_salary.set(row[4])

    def update_employee(self):
        if not self.var_id.get():
            messagebox.showerror("Error", "Please select a record to update!")
            return

        is_valid, msg = validate_inputs(
            self.var_id.get(), self.var_name.get(), self.var_salary.get()
        )
        if not is_valid:
            messagebox.showerror("Validation Error", msg)
            return

        self.db.update_employee(
            int(self.var_id.get()),
            self.var_name.get().strip(),
            self.var_department.get().strip(),
            self.var_designation.get().strip(),
            float(self.var_salary.get() or 0.0),
        )

        self.fetch_data()
        self.clear_fields()
        messagebox.showinfo("Success", "Record updated successfully!")

    def delete_employee(self):
        if not self.var_id.get():
            messagebox.showerror("Error", "Please select a record to delete!")
            return

        if messagebox.askyesno(
            "Confirm Delete", "Are you sure you want to delete this employee?"
        ):
            self.db.delete_employee(int(self.var_id.get()))
            self.fetch_data()
            self.clear_fields()
            messagebox.showinfo("Success", "Record deleted successfully!")

    def search_employee(self):
        search_id = self.var_search.get().strip()
        if not search_id:
            messagebox.showerror("Error", "Please enter an ID in the search box!")
            return

        try:
            rows = self.db.search_by_id(int(search_id))
            if rows:
                self.emp_table.delete(*self.emp_table.get_children())
                for row in rows:
                    self.emp_table.insert("", tk.END, values=row)
            else:
                messagebox.showinfo("Not Found", "No employee found with this ID.")
        except ValueError:
            messagebox.showerror("Error", "Search ID must be a numeric integer!")

    def calculate_payroll(self):
        total = self.db.get_total_payroll()
        messagebox.showinfo(
            "Total Payroll", f"Total Monthly Payroll: PKR/USD {total:,.2f}"
        )

    def export_csv(self):
        rows = self.db.fetch_all()
        success, msg = export_to_csv(rows)
        if success:
            messagebox.showinfo("Export Successful", msg)
        else:
            messagebox.showwarning("Export Warning", msg)


if __name__ == "__main__":
    root = tk.Tk()
    app = EmployeeCRUDApp(root)
    root.mainloop()