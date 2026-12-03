import mysql.connector
from mysql.connector import Error

try:
    connection=mysql.connector.connect(
    host="localhost", user="root", password="123456",database="employeedb")
    
    if connection.is_connected():
        cursor=connection.cursor()
        #insert query
        '''insert_query= "INSERT INTO Employees (EmployeeID,FirstName, LastName, Email, Salary,Gender, DepartmentID) VALUES (11,'Virat', 'kolhi', 'Virat.Kolhi@gmail.com', 20000, 'M', 1 )"
        cursor.execute(insert_query)
        connection.commit()'''
        
        #insert into department table
        '''insert_query= "INSERT INTO departments (DepartmentID,DepartmentName,Location) VALUES (%s,%s,%s)"
        values=("7","DS","Pune")
        cursor.execute(insert_query, values)
        connection.commit()'''
        
        #insert into departments
        '''insert_query= "INSERT INTO departments (DepartmentID,DepartmentName,Location) VALUES (%s,%s,%s)"
        values=[("8","AI","Kandivali"),("9","ML","Borivali"),("10","DL","Dharavi")]
        cursor.executemany(insert_query, values)
        connection.commit()'''
        
        #update the employees
        '''update_query="UPDATE employees SET LastName='Pawar' WHERE FirstName='Virat'"
        cursor.execute(update_query)
        connection.commit()'''
        
        #fetchAll
        '''cursor.execute("SELECT * FROM departments")
        myresult = cursor.fetchall()
        for data in myresult:
            print(data)'''
        
        #fetch by Location
        '''query= "SELECT * FROM departments WHERE Location='Chennai'"
        cursor.execute(query)
        myresult = cursor.fetchall()
        for data in myresult:
            print(data)'''
            
            
        #order by name in employee table    
        '''query= "SELECT * FROM employees ORDER BY FirstName"
        cursor.execute(query)
        myresult = cursor.fetchall()
        for data in myresult:
            print(data)'''
            
        #join query on employee
        query = "SELECT employees.FirstName, employees.LastName, departments.DepartmentName FROM employees INNER JOIN departments ON employees.DepartmentID = departments.DepartmentID"
        cursor.execute(query)
        myresult = cursor.fetchall()
        for data in myresult:
            print(data)
    
except Error as e:
    print(f"Error occured - {e}")
    
finally:
    if "connection" in locals() and connection.is_connected():
        cursor.close()
        connection.close()
        