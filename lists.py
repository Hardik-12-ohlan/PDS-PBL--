
fruits = ["apple", "banana", "cherry"]

print("Original list:", fruits)
print("First element:", fruits[0])
print("Second element:", fruits[1])

fruits[1] = "mango"
print("After updating:", fruits)

fruits.append("orange")
print("After append():", fruits)

fruits.insert(1, "grapes")
print("After insert():", fruits)

fruits.remove("mango")
print("After remove():", fruits)

fruits.pop()
print("After pop():", fruits)