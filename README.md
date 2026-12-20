# Employee Database

A Python application that manages employee data in a SQLite database.
It implements CRUD operations (Create, Read, Update, Delete) using the DAO pattern.

## Project structure

| File | Purpose |
|---|---|
| `employee.py` | `Employee` entity class |
| `employee_dao.py` | `EmployeeDAO` class with all SQL queries |
| `main.py` | Tests all CRUD operations |
| `employee_db.sqlite` | Database file, created automatically on the first run |
| `screenshots/` | Screenshots of the table and the output |

## How to run

Python 3 is required. No extra libraries are needed, because `sqlite3` is built into Python.

```
py main.py
```

Every run inserts new employees. To start with an empty table, delete `employee_db.sqlite` and run the program again.

## Database table `employee`

| Column | Type | Description |
|---|---|---|
| `id` | INTEGER | Primary key, auto-increment |
| `name` | TEXT | Employee name |
| `position` | TEXT | Job position |
| `salary` | REAL | Salary, cannot be negative |
| `hire_date` | TEXT | Hire date in `YYYY-MM-DD` format |

## Class `Employee`

Represents one row of the table.

| Method | Description |
|---|---|
| `__init__(name, position, salary, hire_date, id=None)` | Creates an employee. `id` is `None` until the employee is saved |
| `get_id()`, `get_name()`, `get_position()`, `get_salary()`, `get_hire_date()` | Return field values |
| `set_id()`, `set_name()`, `set_position()`, `set_salary()`, `set_hire_date()` | Change field values |
| `__str__()` | Returns the employee as readable text |

The setters raise `ValueError` for an empty name, a negative salary or a wrong date format.

## Class `EmployeeDAO`

Handles all work with the database.

| Method | Description | Returns |
|---|---|---|
| `__init__(database)` | Connects to the database and creates the table if needed | - |
| `create_table()` | Creates the `employee` table if it does not exist | - |
| `insert(employee)` | Adds a new employee | New ID |
| `get_by_id(id)` | Finds an employee by ID | `Employee` or `None` |
| `get_all()` | Gets all employees | List of `Employee` |
| `update(employee)` | Saves changed details | Number of updated rows |
| `delete(id)` | Deletes an employee by ID | Number of deleted rows |
| `close()` | Closes the connection | - |

## Sample input

```python
alice = Employee("Alice Smith", "Data Analyst", 55000, "2023-03-15")
bob = Employee("Bob Johnson", "Python Developer", 72000, "2022-07-01")
charlie = Employee("Charlie Brown", "QA Engineer", 48000, "2024-01-10")
```

## Sample output

```
=== 1. INSERT ===
Inserted Alice Smith with ID 1
Inserted Bob Johnson with ID 2
Inserted Charlie Brown with ID 3

=== 2. GET BY ID ===
ID: 1, Name: Alice Smith, Position: Data Analyst, Salary: 55000.00, Hire date: 2023-03-15

=== 3. GET ALL ===
ID: 1, Name: Alice Smith, Position: Data Analyst, Salary: 55000.00, Hire date: 2023-03-15
ID: 2, Name: Bob Johnson, Position: Python Developer, Salary: 72000.00, Hire date: 2022-07-01
ID: 3, Name: Charlie Brown, Position: QA Engineer, Salary: 48000.00, Hire date: 2024-01-10

=== 4. UPDATE ===
Before: ID: 1, Name: Alice Smith, Position: Data Analyst, Salary: 55000.00, Hire date: 2023-03-15
Rows updated: 1
After:  ID: 1, Name: Alice Smith, Position: Senior Data Analyst, Salary: 68000.00, Hire date: 2023-03-15

=== 5. DELETE ===
Rows deleted: 1
Search for ID 3: None

=== 6. FINAL TABLE ===
ID: 1, Name: Alice Smith, Position: Senior Data Analyst, Salary: 68000.00, Hire date: 2023-03-15
ID: 2, Name: Bob Johnson, Position: Python Developer, Salary: 72000.00, Hire date: 2022-07-01

=== 7. EXCEPTION HANDLING ===
Error: Salary cannot be negative.
```

## Screenshots

### Employee table

![Employee table](screenshots/table.png)

### Test output

![Test output](screenshots/output.png)