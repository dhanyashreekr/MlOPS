from sql_connection import get_connection
import sqlite3


def execute_query(query, params=()):
    connection = get_connection()
    if connection is None:
        return None

    cursor = connection.cursor()
    try:
        cursor.execute(query, params)
        connection.commit()
        return cursor.rowcount
    except sqlite3.Error as e:
        print(f"SQL Error: {e}")
        connection.rollback()
        return None
    finally:
        connection.close()


def fetch_query(query, params=()):
    connection = get_connection()
    if connection is None:
        return None

    cursor = connection.cursor()
    try:
        cursor.execute(query, params)
        return cursor.fetchall()
    except sqlite3.Error as e:
        print(f"SQL Error: {e}")
        return None
    finally:
        connection.close()