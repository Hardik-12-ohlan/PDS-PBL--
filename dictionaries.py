student = {
    "name": "Hardik",
    "age": 20,
    "branch": "Computer Engineering"
}

print("Original dictionary:", student)
print("Name:", student["name"])

student["age"] = 21
print("After updating age:", student)

student["semester"] = 5
print("After adding semester:", student)

student.pop("branch")
print("After removing branch:", student)

print("Is 'name' present?", "name" in student)