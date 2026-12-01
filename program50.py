"""
    50.Write a program to retrieve database records 
    using fetch one fetch many and fetch all 
    methods.
"""
import mysql.connector

con = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="college"
)

cur = con.cursor()

cur.execute("SELECT * FROM student")

# Fetch one record
print("Fetch One:")
print(cur.fetchone())

# Fetch two records
print("Fetch Many:")
print(cur.fetchmany(2))

# Fetch all remaining records
print("Fetch All:")
print(cur.fetchall())

con.close()
