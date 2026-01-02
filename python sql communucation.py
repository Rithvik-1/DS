import mysql.connector
try:
    conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="12345678"
    )
    if conn.is_connected ():
        print("connected to mysql")
    else:
        print("failed to connect")
except mysql.connector.Error as err:
    print(f"Error: {err}")
finally:
    if conn.is_connected():
        conn.close()
        print("connection closed")


mycursor =conn.cursor()
mycursor.execute("SHOW DATABASES")
for x in mycursor:
    print(x)