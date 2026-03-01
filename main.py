import sqlite3

DB_FILE = "DatabasePySQLite8.db"


def create_table(conn):
    conn.execute(
        """
    CREATE TABLE IF NOT EXISTS employees (
        id INTEGER PRIMARY KEY,
        name TEXT,
        department TEXT,
        salary INTEGER
    )
    """
    )
    conn.commit()


def main():
    with sqlite3.connect(DB_FILE) as conn:
        create_table(conn)

        employees_data = [
        (1, "Pankaj", "HR", 50000),
        (2, "Meghna", "IT", 70000),
        (3, "David", "IT", 60000),
        (4, "Sara", "Finance", 80000),
        (5, "John", "HR", 55000),
    ]
        conn.executemany(
            "INSERT OR REPLACE INTO employees (id, name, department, salary) VALUES (?, ?, ?, ?)",
            employees_data,
        )

        print("All Employees:")
        for row in conn.execute("SELECT * FROM employees"):
            print(row)

        print("\nEmployees earning more than average salary:")
        query1 = """
        SELECT name, salary
        FROM employees
        WHERE salary > (SELECT AVG(salary) FROM employees)
        """
        for row in conn.execute(query1):
            print(row)

        print("\nEmployee(s) with maximum salary:")
        query2 = """
        SELECT name, salary
        FROM employees
        WHERE salary = (SELECT MAX(salary) FROM employees)
        """
        for row in conn.execute(query2):
            print(row)

        print("\nEmployees in same department as Meghna:")
        query3 = """
        SELECT name, department
        FROM employees
        WHERE department = (
            SELECT department FROM employees WHERE name = 'Meghna'
        )
        """
        for row in conn.execute(query3):
            print(row)


