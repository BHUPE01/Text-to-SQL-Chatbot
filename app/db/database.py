import sqlite3
from app.config import DATABASE_PATH

def execute_sql(sql_query: str):
    """
    Executes a validated SQL query and returns result rows and column names.
    """

    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()

    cursor.execute(sql_query)

    rows = cursor.fetchall()
    columns = [description[0] for description in cursor.description] if cursor.description else []

    conn.close()

    return rows, columns
