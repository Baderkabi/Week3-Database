from db_connection import get_db

def add_employee(name, salary, skills):
    db = get_db()
    employees = db.employees

    employee = {
        "name": name,
        "salary": salary,
        "skills": skills
    }

    result = employees.insert_one(employee)
    return result.inserted_id


def get_employees():
    db = get_db()
    return list(db.employees.find())


def update_salary(name, new_salary):
    db = get_db()
    result = db.employees.update_one(
        {"name": name},
        {"$set": {"salary": new_salary}}
    )
    return result.modified_count


def delete_employee(name):
    db = get_db()
    result = db.employees.delete_one({"name": name})
    return result.deleted_count
