a = {1, 2, 3, 4}
b = {3, 4, 5, 6}

print("Set A:", a)
print("Set B:", b)

print("Union:", a | b)
print("Intersection:", a & b)
print("Difference (A - B):", a - b)

a.add(7)
print("After adding 7:", a)

a.remove(2)
print("After removing 2:", a)