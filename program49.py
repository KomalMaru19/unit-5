"""
    49.Write a program to connect Python with a 
    database and execute SQL queries. 
"""
import mysql.connector

con = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="college"
)

cur = con.cursor()

cur.execute("""
CREATE TABLE IF NOT EXISTS student(
    id INT PRIMARY KEY,
    name VARCHAR(50),
    marks INT
)
""")

# Insert record
cur.execute(
    "INSERT INTO student VALUES (%s, %s, %s)",
    (1, "Komal", 90)
)


con.commit()

# Display records
cur.execute("SELECT * FROM student")

for row in cur.fetchall():
    print(row)

con.close()
