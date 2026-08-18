
with open("student.txt", "w") as file:
    file.write("Name: Hardik\n")
    file.write("Subject: Python for Data Science\n")
    file.write("Marks: 85\n")


with open("student.txt", "r") as file:
    print("File Content:")
    print(file.read())

with open("student.txt", "a") as file:
    file.write("Grade: A\n")


with open("student.txt", "r") as file:
    print("Updated File Content:")
    print(file.read())