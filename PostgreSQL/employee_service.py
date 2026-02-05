from db_connection import get_connection

def add_employee(name, salary):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        "INSERT INTO employees (name, salary) VALUES (%s, %s)",
        (name, salary)
    )

    conn.commit()
    cur.close()
    conn.close()

def update_employee(emp_id, name, salary):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        """
        UPDATE employees
        SET name = %s, salary = %s
        WHERE id = %s
        """,
        (name, salary, emp_id)
    )

    conn.commit()
    cur.close()
    conn.close()

def delete_employee(emp_id):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        "DELETE FROM employees WHERE id = %s",
        (emp_id,)
    )

    conn.commit()
    cur.close()
    conn.close()

def get_all_employees():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("SELECT id, name, salary FROM employees")
    rows = cur.fetchall()

    cur.close()
    conn.close()
    return rows

def get_employee(emp_id):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        "SELECT id, name, salary FROM employees WHERE id = %s",
        (emp_id,)
    )

    row = cur.fetchone()

    cur.close()
    conn.close()
    return row
