import mysql.connector

# Connect to MySQL Server (not to a specific database yet)
conn = mysql.connector.connect(
    host="localhost",
    user="root",          # replace with your MySQL username
    password="0987654321" # replace with your MySQL password
)

# Create a cursor object
cursor = conn.cursor()

# 1. Create a new database
database_name = "salesDB"
cursor.execute(f"CREATE DATABASE IF NOT EXISTS {database_name}")
print(f"Database '{database_name}' created successfully!")

# 2. Drop (delete) a database
drop_db = "demo"
cursor.execute(f"DROP DATABASE IF EXISTS {drop_db}")
print(f"Database '{drop_db}' deleted successfully!")

# Close the connection
cursor.close()
conn.close()

