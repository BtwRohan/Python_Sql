import mysql.connector
from mysql.connector import Error

try:
    connection=mysql.connector.connect(
    host="localhost", user="root", password="123456",database="employeedb")
    
    if connection.is_connected():
        cursor=connection.cursor()
        insert_query= "INSERT INTO Employees (EmployeeID,FirstName, LastName, Email, Salary,Gender, DepartmentID) VALUES (11,'Virat', 'kolhi', 'Virat.Kolhi@gmail.com', 20000, 'M', 1 )"
        cursor.execute(insert_query)
        
except Error as e:
    print(f"Error occured - {e}")
    
finally:
    if "connection" in locals() and connection.is_connected():
        cursor.close()
        connection.close()
        