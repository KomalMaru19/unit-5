# create connection and database

import mysql.connector

conn = mysql.connector.connect(
    host = "localhost",
    user = "root",
    password = "")

mycursor = conn.cursor()

mycursor.execute("create database college")

print("database create successfully")

conn.close()
