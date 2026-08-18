# P04 - Membership & Identity Operators
# Student: Hardik

fruits = ["apple", "banana", "cherry"]

print("--- Membership Operator ---")
print("Is 'apple' in fruits?", "apple" in fruits)
print("Is 'mango' not in fruits?", "mango" not in fruits)

print("\n--- Identity Operator ---")
a = [1, 2, 3]
b = [1, 2, 3]
c = a

print("a:", a)
print("b:", b)
print("c:", c)

print("\nComparison results:")
print("Are values equal (a == b)?", a == b)
print("Are references identical (a is b)?", a is b)
print("Are a and c references same object (a is c)?", a is c)
print("Is a distinct from b (a is not b)?", a is not b)