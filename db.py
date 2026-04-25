import mysql.connector

def get_connection():
    return mysql.connector.connect(
        host='mysql-269da51-gamingmulti27-e658.c.aivencloud.com',
        user='avnadmin',
        password = "",
        database='banking',
        db="banking",
        ssl_ca="ca.pem" 
        )
   
conn = get_connection()
cursor = conn.cursor()
cursor.execute('show databases')    