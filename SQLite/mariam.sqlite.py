# 1. Import libraries:
import sqlite3
from sqlite3 import Error


# ___________________________________________________
# 2. Create function to create new connection:
def create_connection(path):
    connection = None
    try:
        connection = sqlite3.connect(path)
        print("Connection to SQLite DB successful")
    except Error as e:
        print(f"The error '{e}' occurred")
    return connection
connection = create_connection("company.sqlite")
# ------------------------------------------------------------
# 3. Create function to execute queries:
def execute_query(connection, query):
    cursor = connection.cursor()
    try:
        cursor.execute(query)
        connection.commit()
        print("Query executed successfully")
    except Error as e:
        print(f"The error '{e}' occurred")


def execute_read_query(connection, query):
    cursor = connection.cursor()
    result = None
    try:
        cursor.execute(query)
        result = cursor.fetchall()
        return result
    except Error as e:
        print(f"The error '{e}' occurred")
# # ___________________________________________________
# 4. Create queries for creating tables:

create_Employees_table = """
CREATE TABLE IF NOT EXISTS Employees (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  name TEXT NOT NULL,
  age INTEGER,
  gender TEXT,
  nationality TEXT
);
"""

create_Position_table = """
CREATE TABLE IF NOT EXISTS Position (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    Salary INTEGER
);
"""

create_Department_table ="""
CREATE TABLE IF NOT EXISTS Department (
    id INTEGER PRIMARY KEY AUTOINCREMENT ,
    name TEXT,
    description TEXT
);
"""

create_Employ_Rate_table ="""
CREATE TABLE IF NOT EXISTS Employ_Rate (
    id INTEGER PRIMARY KEY,
    employ_id INTEGER,
    rate INTEGER,
    FOREIGN KEY (employ_id) REFERENCES Employees(id)
);
"""

create_Employ_position_table ="""
CREATE TABLE IF NOT EXISTS Employ_Position (
    id INTEGER PRIMARY KEY,
    employ_id INTEGER,
    position_id INTEGER,
    FOREIGN KEY (employ_id) REFERENCES Employees(id),
    FOREIGN KEY (position_id) REFERENCES Position(id)
);
"""

create_Employ_Depart_table ="""
CREATE TABLE IF NOT EXISTS Employ_Depart (
    id INTEGER PRIMARY KEY,
    employ_id INTEGER,
    dep_id INTEGER,
    FOREIGN KEY (employ_id) REFERENCES Employees(id),
    FOREIGN KEY (dep_id) REFERENCES Department(id)
);
"""
# execute_query(connection, create_Employees_table)
# execute_query(connection, create_Position_table)
# execute_query(connection, create_Department_table)
# execute_query(connection, create_Employ_Rate_table)
# execute_query(connection, create_Employ_position_table)
# execute_query(connection, create_Employ_Depart_table)
 # ------------------------------------------------------------------------------------
# . Create INSERT queries:

create_Employees = """
INSERT INTO
  Employees (name, age, gender, nationality)
VALUES
  ('Ali', 30, 'Male', 'Saudi'),
  ( 'Sara', 28, 'Female', 'Saudi'),
  ('John', 35, 'Male', 'USA');
"""

create_Position = """
INSERT INTO
  Position (name, Salary)
VALUES
    ('Manager', 15000),
    ('Engineer', 10000),
    ('Technician', 7000);
"""

create_Department = """
INSERT INTO
  Department  (name, description)
VALUES
    ('HR', 'Human Resources'),
    ('IT', 'Information Technology'),
    ('Finance', 'Financial Department');
"""

create_Employ_Rate = """
INSERT INTO
  Employ_Rate  (employ_id, rate)
VALUES
    (1, 90),
    (2, 85),
    (3, 88);
"""

create_Employ_position = """
INSERT INTO
  Employ_Position (employ_id, position_id)
VALUES
    (1, 1),  
    (2, 2),
    (3, 3);
"""

create_Employ_Depart = """
INSERT INTO
  Employ_Depart (employ_id, dep_id)
VALUES
    (1, 2),  
    (2, 1),
    (3, 3);
"""
# execute_query(connection, create_Employees)
# execute_query(connection, create_Position)
# execute_query(connection, create_Department)
# execute_query(connection, create_Employ_Rate)
# execute_query(connection, create_Employ_position)
# execute_query(connection, create_Employ_Depart)

# -------------------------------------------------------
# select_Employees = "SELECT * from Employees"
# Employees = execute_read_query(connection, select_Employees)
# for Employees in Employees:
#     print(Employees)
#
# select_Position = "SELECT * from Position"
# Position = execute_read_query(connection, select_Position)
# for Position in Position:
#    print(Position)
#
select_employees_position_department = """
SELECT
  Employees.name AS employee_name,
  Position.name AS position_name,
  Department.name AS department_name
FROM
  Employees
INNER JOIN Employ_Position ON Employees.id = Employ_Position.employ_id
INNER JOIN Position ON Employ_Position.position_id = Position.id
INNER JOIN Employ_Depart ON Employees.id = Employ_Depart.employ_id
INNER JOIN Department ON Employ_Depart.dep_id = Department.id
"""
# employees_position_department = execute_read_query(connection, select_employees_position_department)
# for employees_position_department in employees_position_department:
#     print(employees_position_department)

#

# display employees whose salaries are less than 10,000
select_low_salary_employees = """
SELECT
  Employees.name AS Employee,
  Position.Salary AS Salary,
  Department.name AS Department
FROM
  Employees,
  Employ_Position,
  Position,
  Employ_Depart,
  Department
WHERE
  Employees.id = Employ_Position.employ_id AND
  Employ_Position.position_id = Position.id AND
  Employees.id = Employ_Depart.employ_id AND
  Employ_Depart.dep_id = Department.id AND
  Position.Salary < 10000
  
  GROUP BY
  Position.name
"""

# low_salary_employees = execute_read_query(connection, select_low_salary_employees)
# for low_salary_employees in low_salary_employees:
#     print(low_salary_employees)

#

# display less rate among employees
select_lowest_rated_employee = """
SELECT
  Employees.name AS Employee,
  Department.name AS Department,
  Employ_Rate.rate AS Rate
FROM
  Employees,
  Employ_Rate,
  Employ_Depart,
  Department
WHERE
  Employees.id = Employ_Rate.employ_id AND
  Employees.id = Employ_Depart.employ_id AND
  Employ_Depart.dep_id = Department.id AND
  Employ_Rate.rate = (
    SELECT MIN(rate) FROM Employ_Rate
  )
GROUP BY
  Employees.id
"""

# lowest_rated_employee = execute_read_query(connection, select_lowest_rated_employee)
# for employee in lowest_rated_employee:
#     print(employee)
#
#
# Update the salary of 'Engineer' to 12000
update_engineer_salary = """
UPDATE Position
SET Salary = 12000
WHERE name = 'Engineer'
"""
# execute_query(connection, update_engineer_salary)
#
# select_engineer_salary = "SELECT name, Salary FROM Position WHERE name = 'Engineer'"
# engineer_salary = execute_read_query(connection, select_engineer_salary)
# for engineer_salary in engineer_salary:
#     print(engineer_salary)

# delete updated salaries for engineers
delete_updated_salary = """
DELETE FROM Position 
WHERE name = 'Engineer' AND Salary = 12000
"""
# execute_query(connection, delete_updated_salary)












