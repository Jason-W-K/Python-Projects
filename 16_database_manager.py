import sqlite3

# Connect to database
connection = sqlite3.connect("company.db")
cursor = connection.cursor()

# Create employee table
cursor.execute("""
CREATE TABLE IF NOT EXISTS employees (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    department TEXT NOT NULL,
    salary REAL NOT NULL
)
""")

connection.commit()


def add_employee():
    name = input("Employee name: ")
    department = input("Department: ")
    salary = float(input("Monthly salary: ").replace(",", ""))

    cursor.execute(
        "INSERT INTO employees (name, department, salary) VALUES (?, ?, ?)",
        (name, department, salary)
    )

    connection.commit()
    print("Employee registered successfully!")


def view_employees():
    cursor.execute("SELECT * FROM employees")
    records = cursor.fetchall()

    print("\n--- EMPLOYEE RECORDS ---")

    for employee in records:
        print(employee)


def search_employee():
    employee_id = input("Enter employee ID: ")

    cursor.execute(
        "SELECT * FROM employees WHERE id = ?",
        (employee_id,)
    )

    result = cursor.fetchone()

    if result:
        print("Employee found:", result)
    else:
        print("Employee not found.")


def update_employee():
    employee_id = input("Employee ID to update: ")
    new_salary = float(input("Enter new salary: "))

    cursor.execute(
        "UPDATE employees SET salary = ? WHERE id = ?",
        (new_salary, employee_id)
    )

    connection.commit()

    if cursor.rowcount > 0:
        print("Employee updated successfully!")
    else:
        print("Employee not found.")


def delete_employee():
    employee_id = input("Employee ID to delete: ")

    cursor.execute(
        "DELETE FROM employees WHERE id = ?",
        (employee_id,)
    )

    connection.commit()

    if cursor.rowcount > 0:
        print("Employee deleted successfully!")
    else:
        print("Employee not found.")


while True:
    print("\n===== COMPANY DATABASE MANAGER =====")
    print("1. Add employee")
    print("2. View employees")
    print("3. Search employee")
    print("4. Update employee salary")
    print("5. Delete employee")
    print("6. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        add_employee()
    elif choice == "2":
        view_employees()
    elif choice == "3":
        search_employee()
    elif choice == "4":
        update_employee()
    elif choice == "5":
        delete_employee()
    elif choice == "6":
        print("Closing database...")
        break
    else:
        print("Invalid choice. Try again.")


connection.close()
print("Database connection closed.")