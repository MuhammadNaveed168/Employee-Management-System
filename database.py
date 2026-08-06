import mysql.connector


class Database:

    def __init__(self, host="localhost", user="root", password="naveed168"):
        self.host = host
        self.user = user
        self.password = password
        self.conn = None
        self.cursor = None
        self.connect()

    def connect(self):
        try:
            # Connect without database first to ensure creation
            self.conn = mysql.connector.connect(
                host=self.host, user=self.user, password=self.password
            )
            self.cursor = self.conn.cursor()

            # Create database if it doesn't exist
            self.cursor.execute("CREATE DATABASE IF NOT EXISTS company_db")
            self.cursor.execute("USE company_db")

            # Create table if it doesn't exist
            self.cursor.execute(
                """
                CREATE TABLE IF NOT EXISTS employees (
                    id INT PRIMARY KEY,
                    name VARCHAR(100) NOT NULL,
                    department VARCHAR(50),
                    designation VARCHAR(50),
                    salary DECIMAL(10, 2)
                )
            """
            )
            self.conn.commit()
        except mysql.connector.Error as err:
            print(f"DB Initialization Error: {err}")
            self.conn = None

    def check_id_exists(self, emp_id):
        try:
            query = "SELECT id FROM employees WHERE id = %s"
            self.cursor.execute(query, (emp_id,))
            return self.cursor.fetchone() is not None
        except mysql.connector.Error:
            return False

    def add_employee(self, emp_id, name, department, designation, salary):
        try:
            query = "INSERT INTO employees (id, name, department, designation, salary) VALUES (%s, %s, %s, %s, %s)"
            self.cursor.execute(
                query, (emp_id, name, department, designation, salary)
            )
            self.conn.commit()
            return True
        except mysql.connector.Error as err:
            print(f"Error adding employee: {err}")
            return False

    def fetch_all(self):
        try:
            query = "SELECT id, name, department, designation, salary FROM employees"
            self.cursor.execute(query)
            return self.cursor.fetchall()
        except mysql.connector.Error:
            return []

    def update_employee(self, emp_id, name, department, designation, salary):
        try:
            query = "UPDATE employees SET name=%s, department=%s, designation=%s, salary=%s WHERE id=%s"
            self.cursor.execute(
                query, (name, department, designation, salary, emp_id)
            )
            self.conn.commit()
            return True
        except mysql.connector.Error as err:
            print(f"Error updating employee: {err}")
            return False

    def delete_employee(self, emp_id):
        try:
            query = "DELETE FROM employees WHERE id = %s"
            self.cursor.execute(query, (emp_id,))
            self.conn.commit()
            return True
        except mysql.connector.Error as err:
            print(f"Error deleting employee: {err}")
            return False

    def search_by_id(self, emp_id):
        try:
            query = "SELECT id, name, department, designation, salary FROM employees WHERE id = %s"
            self.cursor.execute(query, (emp_id,))
            return self.cursor.fetchall()
        except mysql.connector.Error:
            return []

    def get_total_payroll(self):
        try:
            query = "SELECT SUM(salary) FROM employees"
            self.cursor.execute(query)
            result = self.cursor.fetchone()[0]
            return float(result) if result else 0.0
        except mysql.connector.Error:
            return 0.0