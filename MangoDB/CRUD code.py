# CREATE
emp_id = add_employee(
    name="Salem",
    salary=11550,
    skills=[]
)
# READ
employees = get_employees()
for emp in employees:
    print(emp)

# UPDATE
updated = update_salary("Bader", 17000)
print("Updated:", updated)

# DELETE
deleted = delete_employee("Bader")
print("Deleted:", deleted)

# just take the action that you want to ues ...