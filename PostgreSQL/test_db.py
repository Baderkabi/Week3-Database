# All The CRUD in this DB

#CREATE
add_employee("Talal", 9050)

#READ ALL
print("All Employees:")
employees = get_all_employees()
for emp in employees:
    print(emp)

# READ BY ID
print("\nEmployee with ID = 1:")
emp = get_employee()
print(emp)

#UPDATE
update_employee(1, "Saad Updated", 12000)

print("\nAfter Update:")
print(get_employee(1))

#DELETE
delete_employee(11)

print("\nAfter Delete:")
employees = get_all_employees()
for emp in employees:
    print(emp)
