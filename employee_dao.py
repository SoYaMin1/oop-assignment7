import sqlite3
from employee import Employee


class EmployeeDAO:
    """Data Access Object: all SQL for the employee table is kept here."""

    def __init__(self, database):
        # The database file is created if it does not exist
        self.conn = sqlite3.connect(database)
        self.cursor = self.conn.cursor()
        self.create_table()

    def create_table(self):
        sql = '''
            CREATE TABLE IF NOT EXISTS employee (
                id INTEGER NOT NULL PRIMARY KEY AUTOINCREMENT,
                name TEXT,
                position TEXT,
                salary REAL,
                hire_date TEXT
            )
        '''
        self.cursor.execute(sql)
        self.conn.commit()

    def insert(self, employee: Employee):
        """Insert an employee, store the new id in the object and return it."""
        sql = '''
            INSERT INTO employee (name, position, salary, hire_date)
            VALUES (?, ?, ?, ?)
        '''
        self.cursor.execute(sql, (employee.get_name(), employee.get_position(),
                                  employee.get_salary(), employee.get_hire_date()))
        self.conn.commit()
        employee.set_id(self.cursor.lastrowid)
        return employee.get_id()

    def get_by_id(self, id: int):
        """Return the Employee with this id, or None if it does not exist."""
        sql = '''
            SELECT id, name, position, salary, hire_date
            FROM employee
            WHERE id = ?
        '''
        self.cursor.execute(sql, (id,))
        row = self.cursor.fetchone()
        if row is None:
            return None
        return self._row_to_employee(row)

    def get_all(self):
        """Return a list of all employees ordered by id."""
        sql = '''
            SELECT id, name, position, salary, hire_date
            FROM employee
            ORDER BY id ASC
        '''
        self.cursor.execute(sql)
        return [self._row_to_employee(row) for row in self.cursor.fetchall()]

    def update(self, employee: Employee):
        """Save changed details. Return the number of updated rows."""
        sql = '''
            UPDATE employee
            SET name = ?, position = ?, salary = ?, hire_date = ?
            WHERE id = ?
        '''
        self.cursor.execute(sql, (employee.get_name(), employee.get_position(),
                                  employee.get_salary(), employee.get_hire_date(),
                                  employee.get_id()))
        self.conn.commit()
        return self.cursor.rowcount

    def delete(self, id: int):
        """Delete an employee by id. Return the number of deleted rows."""
        sql = '''
            DELETE FROM employee
            WHERE id = ?
        '''
        self.cursor.execute(sql, (id,))
        self.conn.commit()
        return self.cursor.rowcount

    def close(self):
        self.conn.close()

    def _row_to_employee(self, row):
        return Employee(id=row[0], name=row[1], position=row[2],
                        salary=row[3], hire_date=row[4])