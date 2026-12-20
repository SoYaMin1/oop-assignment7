import sqlite3
from employee import Employee
from employee_dao import EmployeeDAO

DATABASE = "employee_db.sqlite"


def print_all(dao):
    for employee in dao.get_all():
        print(employee)

dao = None
try:
    dao = EmployeeDAO(DATABASE)

    print("=== 1. INSERT ===")
    alice = Employee("Alice Smith", "Data Analyst", 55000, "2023-03-15")
    bob = Employee("Bob Johnson", "Python Developer", 72000, "2022-07-01")
    charlie = Employee("Charlie Brown", "QA Engineer", 48000, "2024-01-10")
    for employee in (alice, bob, charlie):
        new_id = dao.insert(employee)
        print(f"Inserted {employee.get_name()} with ID {new_id}")

    print("\n=== 2. GET BY ID ===")
    print(dao.get_by_id(alice.get_id()))

    print("\n=== 3. GET ALL ===")
    print_all(dao)

    print("\n=== 4. UPDATE ===")
    print("Before:", dao.get_by_id(alice.get_id()))
    alice.set_position("Senior Data Analyst")
    alice.set_salary(68000)
    print("Rows updated:", dao.update(alice))
    print("After: ", dao.get_by_id(alice.get_id()))

    print("\n=== 5. DELETE ===")
    print("Rows deleted:", dao.delete(charlie.get_id()))
    print(f"Search for ID {charlie.get_id()}:", dao.get_by_id(charlie.get_id()))

    print("\n=== 6. FINAL TABLE ===")
    print_all(dao)

    print("\n=== 7. EXCEPTION HANDLING ===")
    try:
        Employee("Test User", "Intern", -100, "2024-05-01")
    except ValueError as e:
        print(f"Error: {e}")

except sqlite3.Error as e:
    print(f"Database error: {e}")
finally:
    if dao is not None:
        dao.close()
