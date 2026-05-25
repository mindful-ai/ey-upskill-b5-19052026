import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).parent

DB_PATH = BASE_DIR / "employees.db"

conn = sqlite3.connect(DB_PATH)

cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS employees (
    id INTEGER PRIMARY KEY,
    name TEXT,
    department TEXT,
    salary INTEGER
)
""")

employees = [
    (1, "John", "Engineering", 90000),
    (2, "Alice", "HR", 70000),
    (3, "Bob", "Finance", 80000),
]

cursor.executemany(
    """
    INSERT OR REPLACE INTO employees
    VALUES (?, ?, ?, ?)
    """,
    employees
)

conn.commit()

print("Database initialized successfully")

conn.close()