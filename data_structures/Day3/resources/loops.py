"""
Day 3 Lesson: Loops in Python

This file introduces loops in Python: for loops, while loops, loops with range(),
and using enumerate. It includes examples and explanations.
"""

# -------------------------------
# 1. For loop over a list
# -------------------------------

fruits = ["apple", "banana", "cherry"]

# Loop through each element in the list
for fruit in fruits:
    print(f"Fruit: {fruit}")

# -------------------------------
# 2. For loop with range()
# -------------------------------

# Loop from 0 to 4 (5 times)
for i in range(5):
    print(f"Loop iteration: {i}")

# Loop from 2 to 6
for i in range(2, 7):
    print(f"Number: {i}")

# Loop from 10 to 1, stepping backwards
for i in range(10, 0, -2):
    print(f"Countdown: {i}")

# -------------------------------
# 3. While loop
# -------------------------------

count = 0
# Loop while the condition is True
while count < 5:
    print(f"While loop count: {count}")
    count += 1  # Make sure to update the counter to avoid infinite loop

# -------------------------------
# 4. Using enumerate
# -------------------------------

names = ["Alice", "Bob", "Charlie"]

# enumerate gives both index and value
for index, name in enumerate(names):
    print(f"Index {index}: {name}")

# -------------------------------
# 5. Combining loops with conditions
# -------------------------------

numbers = [10, -3, 5, -7, 2]

# Find all negative numbers
negative_numbers = []
for num in numbers:
    if num < 0:
        negative_numbers.append(num)
print(f"Negative numbers: {negative_numbers}")

# Subtract index from numbers (ignore non-numbers)
mixed_list = [10, 'a', 5, -2]
result_list = []

for index, value in enumerate(mixed_list):
    if isinstance(value, int) or isinstance(value, float):
        result_list.append(value - index)
    else:
        result_list.append(value)
print(f"Modified list: {result_list}")

# -------------------------------
# 6. Nested loops
# -------------------------------

# Print a right-angled triangle
height = 5
for i in range(1, height + 1):
    print("*" * i)

# -------------------------------
# End of Day 3 Lesson
# -------------------------------
