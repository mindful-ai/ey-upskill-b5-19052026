import sqlite3
from pathlib import Path

from fastmcp import FastMCP

mcp = FastMCP("Employee Server")

BASE_DIR = Path(__file__).parent

DB_PATH = BASE_DIR / "employees.db"


def get_connection():
    return sqlite3.connect(DB_PATH)


@mcp.tool
def list_employees() -> list:

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM employees"
    )

    rows = cursor.fetchall()

    conn.close()

    return [
        {
            "id": r[0],
            "name": r[1],
            "department": r[2],
            "salary": r[3]
        }
        for r in rows
    ]


@mcp.tool
def get_employee(emp_id: int) -> dict:

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM employees WHERE id=?",
        (emp_id,)
    )

    row = cursor.fetchone()

    conn.close()

    if not row:
        return {
            "error": "Employee not found"
        }

    return {
        "id": row[0],
        "name": row[1],
        "department": row[2],
        "salary": row[3]
    }


@mcp.tool
def add_employee(
    name: str,
    department: str,
    salary: int
) -> dict:

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO employees(name, department, salary)
        VALUES (?, ?, ?)
        """,
        (name, department, salary)
    )

    conn.commit()

    employee_id = cursor.lastrowid

    conn.close()

    return {
        "message": "Employee added",
        "employee_id": employee_id
    }


if __name__ == "__main__":
    mcp.run()