from employee_service import (
    add_employee,
    get_employees,
    update_salary,
    delete_employee
)

# CREATE
emp_id = add_employee(
    name="Salem",
    salary=11550,
    skills=[]
)
print("Inserted ID:", emp_id)

