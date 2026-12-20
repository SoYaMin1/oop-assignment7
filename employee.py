from datetime import datetime


class Employee:
    """Entity class: one object represents one row of the employee table."""

    def __init__(self, name, position, salary, hire_date, id=None):
        # id is None until the employee is saved in the database
        self.set_id(id)
        self.set_name(name)
        self.set_position(position)
        self.set_salary(salary)
        self.set_hire_date(hire_date)

    # Getters
    def get_id(self):
        return self.id

    def get_name(self):
        return self.name

    def get_position(self):
        return self.position

    def get_salary(self):
        return self.salary

    def get_hire_date(self):
        return self.hire_date

    # Setters
    def set_id(self, id):
        self.id = id

    def set_name(self, name):
        if not name.strip():
            raise ValueError("Name cannot be empty.")
        self.name = name

    def set_position(self, position):
        self.position = position

    def set_salary(self, salary):
        salary = float(salary)
        if salary < 0:
            raise ValueError("Salary cannot be negative.")
        self.salary = salary

    def set_hire_date(self, hire_date):
        # Raises ValueError if the date is not in YYYY-MM-DD format
        datetime.strptime(hire_date, "%Y-%m-%d")
        self.hire_date = hire_date

    def __str__(self):
        return (f"ID: {self.id}, Name: {self.name}, Position: {self.position}, "
                f"Salary: {self.salary:.2f}, Hire date: {self.hire_date}")