import sqlite3
import os

# This forces the database file to be created in the EXACT same folder as this script
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_NAME = os.path.join(BASE_DIR, "employee.db")

def get_connection(db_path=DB_NAME):
    """
    Establishes and returns a connection to the specified SQLite database file.
    Ensures that errors are safely caught and logs the connection event.
    """
    try:
        connection = sqlite3.connect(db_path)
        return connection
    except sqlite3.Error as e:
        print(f"[Database Connection Error]: Could not connect to {db_path}. Details: {e}")
        return None

def get_company_connection():
    return get_connection(os.path.join(BASE_DIR, "company.db"))