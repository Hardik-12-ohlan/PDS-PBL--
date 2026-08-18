import csv

data = [
    ["Name", "Subject", "Marks"],
    ["Hardik", "Python", 85],
    ["Rahul", "Python", 78],
    ["Priya", "Python", 92]
]

with open("students.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerows(data)

with open("students.csv", "r") as file:
    reader = csv.reader(file)

    for row in reader:
        print(row)