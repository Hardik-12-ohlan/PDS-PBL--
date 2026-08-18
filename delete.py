import mysql.connector

connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root",
    database="college"
)

cursor = connection.cursor()

query = "DELETE FROM students WHERE name = %s"
values = ("Hardik",)

cursor.execute(query, values)
connection.commit()

print("Record deleted successfully.")

cursor.close()
connection.close()