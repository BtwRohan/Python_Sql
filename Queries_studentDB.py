import mysql.connector
from mysql.connector import Error

try:
    connection=mysql.connector.connect(
    host="localhost", user="root", password="123456",database="Studentdb")
    
    if connection.is_connected():
        cursor=connection.cursor()
        
except Error as e:
    print(f"Error occured - {e}")
    
finally:
    if "connection" in locals() and connection.is_connected():
        cursor.close()
        connection.close()