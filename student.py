from sql import execute_query, fetch_query
import sqlite3

def init_db():
    """
    Initializes the student table schema.
    Includes an automated migration patch to dynamically add the 'fees' column
    if an older database file structure is detected on the disk.
    """
    # 1. Base table creation statement with the new fees column
    query = """
        CREATE TABLE IF NOT EXISTS student (
            student_id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            department TEXT NOT NULL,
            mentor_id INTEGER,
            fees INTEGER DEFAULT 0
        )
    """
    execute_query(query)

    # 2. Migration patch check: Ensure 'fees' column exists in runtime file
    try:
        columns_info = fetch_query("PRAGMA table_info(student)")
        if columns_info:
            existing_columns = [col[1] for col in columns_info]
            if 'fees' not in existing_columns:
                print("\n[Migration] Older database structure detected. Patching 'fees' column...")
                execute_query("ALTER TABLE student ADD COLUMN fees INTEGER DEFAULT 0")
                print("[Migration] Patch applied successfully.")
    except Exception as e:
        print(f"[Migration Error] Failed to verify or patch student schema: {e}")

def add_student(student_id, name, dept, mentor_id=None, fees=0):
    """Inserts a new student, including their fee structure."""
    query = "INSERT INTO student (student_id, name, department, mentor_id, fees) VALUES (?, ?, ?, ?, ?)"
    result = execute_query(query, (student_id, name, dept, mentor_id, fees))
    return result is not None

def get_all_students():
    """Fetches all rows from the database, now tracking 5 clear data points per row."""
    query = "SELECT student_id, name, department, mentor_id, fees FROM student"
    rows = fetch_query(query)  #  Fixed: passing the SQL query string
    return rows if rows is not None else []