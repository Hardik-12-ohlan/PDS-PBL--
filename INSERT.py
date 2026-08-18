import mysql.connector

connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root",
    database="college"
)

cursor = connection.cursor()

query = "INSERT INTO students (name, subject, marks) VALUES (%s, %s, %s)"
values = ("Hardik", "Python", 85)

cursor.execute(query, values)
connection.commit()

print("Record inserted successfully.")

cursor.close()
connection.close()