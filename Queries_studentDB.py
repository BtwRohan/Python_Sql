import mysql.connector
from mysql.connector import Error

try:
    connection=mysql.connector.connect(
    host="localhost", user="root", password="123456",database="Studentdb")
    
    if connection.is_connected():
        cursor=connection.cursor()
        
        #insert into department
        '''insert_query= "INSERT INTO department (dept_id, dept_name, hod) VALUES (9,'MCA', 'Dr Virat' )"
        cursor.execute(insert_query)
        connection.commit()'''
        
        #insert into student table
        '''insert_query = "INSERT INTO students (student_ID,student_name,Gender,city,dept_ID,admission_year) VALUES (117,'Shantabai','Female','Badlapur',1,2025)"
        cursor.execute(insert_query)
        connection.commit()'''
        
        #update the student
        '''update_query="UPDATE students SET city='Kolhapur' WHERE student_name='Bala'"
        cursor.execute(update_query)
        connection.commit()'''
        
        #FetchAll
        '''cursor.execute("SELECT * FROM department")
        myresult = cursor.fetchall()
        for data in myresult:
            print(data)'''
            
        #Fetch by city
        '''query= "SELECT * FROM students WHERE city='pune'"
        cursor.execute(query)
        myresult = cursor.fetchall()
        for data in myresult:
            print(data)'''
        
        
except Error as e:
    print(f"Error occured - {e}")
    
finally:
    if "connection" in locals() and connection.is_connected():
        cursor.close()
        connection.close()