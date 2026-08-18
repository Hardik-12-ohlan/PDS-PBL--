print("--- while loop ---")
count = 1
while count <= 5:
    print("Count:", count)
    count += 1

print("\n--- for loop ---")
numbers = (10, 20, 30, 40, 50)
for number in numbers:
    print("Number:", number)

print("\nNumbers from 1 to 5:")
for i in range(1, 6):
    print(i)

print("\n--- Nested loop ---")
for i in range(1, 4):
    for j in range(1, 4):
        print(i, j)

print("\n--- break ---")
for i in range(1, 6):
    if i == 4:
        break
    print(i)

print("\n--- continue ---")
for i in range(1, 6):
    if i == 3:
        continue
    print(i)

print("\n--- pass ---")
for i in range(1, 4):
    if i == 2:
        pass
    print(i)