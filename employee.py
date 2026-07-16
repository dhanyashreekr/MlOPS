from sql import execute_query, fetch_query
import sqlite3


def init_db():
    """
    Initializes the employee table schema.
    Includes an automated migration patch to dynamically add the 'experience' column
    if an older database file structure is detected on the disk.
    """
    # 1. Base table creation statement
    query = """
        CREATE TABLE IF NOT EXISTS employee (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            department TEXT NOT NULL,
            salary INTEGER NOT NULL,
            experience INTEGER DEFAULT 0
        )
    """
    execute_query(query)

    # 2. Migration patch check: Ensure 'experience' column exists in runtime file
    try:
        # Check table info layout using SQLite PRAGMA
        columns_info = fetch_query("PRAGMA table_info(employee)")
        if columns_info:
            # Extract column names from index 1 of the metadata rows
            existing_columns = [col[1] for col in columns_info]

            if 'experience' not in existing_columns:
                print("\n[Migration] Older database structure detected. Patching 'experience' column...")
                execute_query("ALTER TABLE employee ADD COLUMN experience INTEGER DEFAULT 0")
                print("[Migration] Patch applied successfully.")
    except Exception as e:
        print(f"[Migration Error] Failed to verify or patch table schema: {e}")


def add_employee(emp_id, name, dept, salary, experience=0):
    """Inserts a new employee, including their experience layer."""
    query = "INSERT INTO employee (id, name, department, salary, experience) VALUES (?, ?, ?, ?, ?)"
    result = execute_query(query, (emp_id, name, dept, salary, experience))

    if result is None:
        print(f"\nError: Could not add employee. Employee ID {emp_id} might already exist.")
        return False
    return True


def remove_employee(emp_id):
    """Removes an employee by their unique ID."""
    query = "DELETE FROM employee WHERE id = ?"
    rows_affected = execute_query(query, (emp_id,))
    return rows_affected is not None and rows_affected > 0


def get_employee_name(emp_id):
    """Retrieves an employee's name using their ID."""
    query = "SELECT name FROM employee WHERE id = ?"
    row = fetch_query(query, (emp_id,))
    return row[0][0] if row else None


def update_employee(emp_id, name, dept, salary, experience=0):
    """Updates an employee's existing details, including their experience status."""
    query = "UPDATE employee SET name = ?, department = ?, salary = ?, experience = ? WHERE id = ?"
    rows_affected = execute_query(query, (name, dept, salary, experience, emp_id))
    return rows_affected is not None and rows_affected > 0


def get_all_employees():
    """Fetches all rows from the database, packing 5 clear data points per row."""
    query = "SELECT id, name, department, salary, experience FROM employee"
    rows = fetch_query(query)
    return rows if rows is not None else []