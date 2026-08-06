import csv


def export_to_csv(data, filename="payroll_export.csv"):
    """Exports employee data to a CSV file."""
    if not data:
        return False, "No employee data available to export."

    try:
        with open(filename, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(
                ["ID", "Name", "Department", "Designation", "Salary"]
            )
            writer.writerows(data)
        return True, f"Data successfully exported to '{filename}'."
    except Exception as e:
        return False, f"CSV Export Error: {e}"


def validate_inputs(emp_id, name, salary):
    """Validates user inputs from the form."""
    if not emp_id or not name:
        return False, "Employee ID and Name are mandatory fields!"

    try:
        int_id = int(emp_id)
        if int_id <= 0:
            return False, "Employee ID must be greater than 0."
    except ValueError:
        return False, "Employee ID must be a numeric integer."

    try:
        float_sal = float(salary) if salary else 0.0
        if float_sal < 0:
            return False, "Salary cannot be negative."
    except ValueError:
        return False, "Salary must be a valid number."

    return True, "Valid"