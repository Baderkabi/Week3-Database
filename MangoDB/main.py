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
#
# # READ
# employees = get_employees()
# for emp in employees:
#     print(emp)
#
# # UPDATE
# updated = update_salary("Bader", 17000)
# print("Updated:", updated)
#
# # DELETE
# deleted = delete_employee("Bader")
# print("Deleted:", deleted)
