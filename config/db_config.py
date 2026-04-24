import mysql.connector

def get_connection():
    connection = mysql.connector.connect(
        host="localhost",
        user="app_user",
        password="password123",
        port="3306",
        database="python_practice"
    )
    return connection
