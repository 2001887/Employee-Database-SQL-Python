# 1, Import libraries:
import mysql.connector
from mysql.connector import Error


# # __________________________________________
#
#
# 2. Connects to the MySQL database server:
def create_connection(host_name, user_name, user_password , database):
    connection = None
    try:
        connection = mysql.connector.connect(
            host=host_name,
            user=user_name,
            passwd=user_password,
            database=database



        )
        print("Connection to MySQL DB successful")
    except Error as e:
        print(f"The error '{e}' occurred")

    return connection


connection = create_connection("localhost", "root", "", database="com_sq")


# # __________________________________________
# #
# #
# # 3. Create the database:
# def create_database(connection, query):
#     cursor = connection.cursor()
#     try:
#         cursor.execute(query)
#         print("Database created successfully")
#     except Error as e:
#         print(f"The error '{e}' occurred")
#
#
# create_database_query = "CREATE DATABASE com_sq"
# create_database(connection, create_database_query)
# #
#
# # __________________________________________
# #
#
# 4. Create function to excute queries:
def execute_query(connection, query):
    cursor = connection.cursor()
    try:
        cursor.execute(query)
        connection.commit()
        print("Query executed successfully")
    except Error as e:
        print(f"The error '{e}' occurred")


# # # __________________________________________

create_Employees_table = """
CREATE TABLE IF NOT EXISTS Employees (
  id INTEGER AUTO_INCREMENT,
  name TEXT NOT NULL,
  age INTEGER,
  gender TEXT,
  nationality TEXT,
  PRIMARY KEY (id)
) ENGINE = InnoDB
"""

create_Position_table = """
CREATE TABLE IF NOT EXISTS Position (
  id INTEGER AUTO_INCREMENT,
    name TEXT,
    Salary INTEGER,
    PRIMARY KEY (id)
) ENGINE = InnoDB
"""

create_Department_table ="""
CREATE TABLE IF NOT EXISTS Department (
    id INTEGER AUTO_INCREMENT ,
    name TEXT,
    description TEXT,
    PRIMARY KEY (id)
) ENGINE = InnoDB
"""

create_Employ_Rate_table ="""
CREATE TABLE IF NOT EXISTS Employ_Rate (
    id INTEGER ,
    employ_id INTEGER,
    rate INTEGER,
    FOREIGN KEY (employ_id) REFERENCES Employees(id)
) ENGINE = InnoDB
"""

create_Employ_position_table = """
CREATE TABLE IF NOT EXISTS Employ_Position (
    id INTEGER,
    employ_id INTEGER,
    position_id INTEGER,
    FOREIGN KEY (employ_id) REFERENCES Employees(id),
    FOREIGN KEY (position_id) REFERENCES `Position`(id)
) ENGINE = InnoDB
"""


create_Employ_Depart_table ="""
CREATE TABLE IF NOT EXISTS Employ_Depart (
    id INTEGER ,
    employ_id INTEGER,
    dep_id INTEGER,
    FOREIGN KEY (employ_id) REFERENCES Employees(id),
    FOREIGN KEY (dep_id) REFERENCES Department(id)
) ENGINE = InnoDB
"""

# execute_query(connection, create_Employees_table)
# # execute_query(connection, create_Position_table)
# # execute_query(connection, create_Department_table)
# execute_query(connection, create_Employ_Rate_table)
# execute_query(connection, create_Employ_position_table)
# execute_query(connection, create_Employ_Depart_table)

#---------------------------------------------------------------

# Create INSERT queries:
create_Employees_query = " INSERT INTO Employees (name, age, gender, nationality) VALUES (%s, %s, %s, %s) "
Employees_val =[ ('Ali', 30, 'Male', 'Saudi'),
  ( 'Sara', 28, 'Female', 'Saudi'),
  ('John', 35, 'Male', 'USA') ]
# cursor = connection.cursor()
# cursor.executemany(create_Employees_query, Employees_val)
# connection.commit()

create_Position_query = " INSERT INTO Position (name, Salary) VALUES ( %s, %s) "
Positions_val =[ ('Manager', 15000),
    ('Engineer', 10000),
    ('Technician', 7000) ]
# cursor = connection.cursor()
# cursor.executemany(create_Position_query, Positions_val)
# connection.commit()


create_Department_query = " INSERT INTO Department (name, description) VALUES ( %s, %s) "
Department_val =[ ('HR', 'Human Resources'),
    ('IT', 'Information Technology'),
    ('Finance', 'Financial Department')]
# cursor = connection.cursor()
# cursor.executemany(create_Department_query, Department_val)
# connection.commit()

create_Employ_Rate = " INSERT INTO Employ_Rate (employ_id, rate) VALUES ( %s, %s) "
Employ_Rate_val =[ (1, 90),
    (2, 85),
    (3, 88)]
# cursor = connection.cursor()
# cursor.executemany(create_Employ_Rate, Employ_Rate_val)
# connection.commit()

create_Employ_position = " INSERT INTO Employ_position (employ_id, position_id) VALUES ( %s, %s) "
Employ_position_val =[ (1, 1),
    (2, 2),
    (3, 3)]
# cursor = connection.cursor()
# cursor.executemany(create_Employ_position, Employ_position_val)
# connection.commit()

create_Employ_Depart = " INSERT INTO Employ_Depart (employ_id, dep_id) VALUES ( %s, %s) "
Employ_Depart_val =[ (1, 2),
    (2, 1),
    (3, 3)]
# cursor = connection.cursor()
# cursor.executemany(create_Employ_Depart, Employ_Depart_val)
# connection.commit()

#--------------------------------------------------------------------------------------------------
def execute_read_query(connection, query):
    cursor = connection.cursor()
    result = None
    try:
        cursor.execute(query)
        result = cursor.fetchall()
        return result
    except Error as e:
        print(f"The error '{e}' occurred")
#--------------------------------------------------------------------------------------------------------
#  Create SELECT queries:

select_Employees = "SELECT * from Employees"
Employees = execute_read_query(connection, select_Employees)
# for Employees in Employees:
#     print(Employees)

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
#  print(employees_position_department)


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

#--------------------------------------------------------------------------------------------------------------
# Update the salary of 'Engineer' to 12000
update_engineer_salary = """
UPDATE Position
SET Salary = 12000
WHERE name = 'Engineer'
"""
# execute_query(connection, update_engineer_salary)

#--------------------------------------------------------------------------------------------------------------

# Create Delete queries:
delete_employ_rate = "DELETE FROM Employ_Rate WHERE employ_id IN (1)"
# execute_query(connection, delete_employ_rate)



