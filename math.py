

import math
import random
import statistics


number = 25
print("Square Root:", math.sqrt(number))
print("Power:", math.pow(2, 3))


random_number = random.randint(1, 100)
print("Random Number:", random_number)


marks = [70, 80, 75, 90, 85]

print("Marks:", marks)
print("Mean:", statistics.mean(marks))
print("Median:", statistics.median(marks))
print("Standard Deviation:", round(statistics.stdev(marks), 2))
