import sqlite3
from app.config import DATABASE_PATH

def get_db_schema() -> str:
    """
    Extracts table and column information from the SQLite database
    and returns it as a formatted string.
    """

    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT name FROM sqlite_master
        WHERE type='table' AND name NOT LIKE 'sqlite_%';
    """)

    tables = cursor.fetchall()
    schema_parts = []

    for (table_name,) in tables:
        cursor.execute(f"PRAGMA table_info({table_name});")
        columns = cursor.fetchall()
        column_names = [col[1] for col in columns]
        schema_parts.append(f"{table_name}({', '.join(column_names)})")

    conn.close()

    return "\n".join(schema_parts)
