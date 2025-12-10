import mysql.connector

database = mysql.connector.connect(
    host = 'localhost',
    user = 'root',
    passwd = 'password123',
    port = '3360'
)

cursor = database.cursor()

cursor.execute("CREATE DATABASE IF NOT EXISTS crm_db")