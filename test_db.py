import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Sandeep@2724",
    database="sales_dw"
)

print("Connected to MySQL successfully!")

conn.close()