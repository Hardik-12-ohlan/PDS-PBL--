import mysql.connector

connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root",
    database="college"
)

cursor = connection.cursor()

query = "UPDATE students SET marks = %s WHERE name = %s"
values = (90, "Hardik")

cursor.execute(query, values)
connection.commit()

print("Record updated successfully.")

cursor.close()
connection.close()