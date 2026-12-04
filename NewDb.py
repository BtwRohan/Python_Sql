
import mysql.connector

connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="123456"
)
cursor = connection.cursor()

cursor.execute("CREATE DATABASE IF NOT EXISTS Temporary")

cursor.execute("USE Temporary")
create_table_query = """
CREATE TABLE IF NOT EXISTS users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)
"""
cursor.execute(create_table_query)
print("Table created ")
cursor.close()
connection.close()
