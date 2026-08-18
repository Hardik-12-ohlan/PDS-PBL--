import pickle

data = {
    "Name": "Hardik",
    "Subject": "Python for Data Science",
    "Marks": 85
}

with open("student.dat", "wb") as file:
    pickle.dump(data, file)

with open("student.dat", "rb") as file:
    result = pickle.load(file)

print("Binary File Data:")
print(result)