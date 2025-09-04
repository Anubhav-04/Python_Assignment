# Write a code to create a list of 5 random numbers between 1 and 100, sort it in ascending order, and print the result.(replaced)

import random as r

numbers = []

for i in range(1,6):
    numbers.append(r.randint(1,100))
print("List of numbers before sorting :- ",numbers)
numbers.sort()
print(f"List of numbers after sorting :- {numbers}")