"""
Day 2 Lesson: Python String Methods

This file explains important string methods in Python and gives examples
of how to use them. Use this as a reference while practicing exercises.
"""

# -------------------------------
# 1. Changing case
# -------------------------------

text = "Hello World"

# Convert to lowercase
print(text.lower())  # Output: "hello world"

# Convert to uppercase
print(text.upper())  # Output: "HELLO WORLD"

# Capitalize the first letter of the string
print(text.capitalize())  # Output: "Hello world"

# Capitalize the first letter of each word
print(text.title())  # Output: "Hello World"

# -------------------------------
# 2. Removing whitespace
# -------------------------------

text_with_spaces = "   Python   "

# Remove spaces at the beginning and end
print(text_with_spaces.strip())  # Output: "Python"

# Remove spaces at the beginning only
print(text_with_spaces.lstrip())  # Output: "Python   "

# Remove spaces at the end only
print(text_with_spaces.rstrip())  # Output: "   Python"

# -------------------------------
# 3. Splitting and joining strings
# -------------------------------

sentence = "Python is fun"

# Split string into a list of words
words = sentence.split()
print(words)  # Output: ['Python', 'is', 'fun']

# Join a list of words into a string
joined = "-".join(words)
print(joined)  # Output: "Python-is-fun"

# -------------------------------
# 4. Searching in strings
# -------------------------------

text = "I love Python"

# Check if string starts with a substring
print(text.startswith("I love"))  # Output: True

# Check if string ends with a substring
print(text.endswith("Python"))  # Output: True

# Find the index of a substring
print(text.find("Python"))  # Output: 7

# Count occurrences of a substring
print(text.count("o"))  # Output: 2

# Replace a substring
new_text = text.replace("Python", "Java")
print(new_text)  # Output: "I love Java"

# -------------------------------
# 5. Checking characters
# -------------------------------

char = "A"

# Check if character is uppercase
print(char.isupper())  # Output: True

# Check if character is lowercase
print(char.islower())  # Output: False

# Check if character is a digit
print(char.isdigit())  # Output: False

# Check if character is a letter
print(char.isalpha())  # Output: True

# -------------------------------
# 6. Slicing strings
# -------------------------------

text = "Python"

# Access substring
print(text[0:4])  # Output: "Pyth"

# Reverse string
print(text[::-1])  # Output: "nohtyP"

# -------------------------------
# 7. Using the string module
# -------------------------------

import string

# All punctuation
print(string.punctuation)  # Output: '!"#$%&\'()*+,-./:;<=>?@[\\]^_`{|}~'

# All ASCII letters
print(string.ascii_letters)  # Output: 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ'

# All digits
print(string.digits)  # Output: '0123456789'

# Example: remove punctuation from a string
sample = "Hello, World!"
cleaned = "".join(c for c in sample if c not in string.punctuation)
print(cleaned)  # Output: "Hello World"

# -------------------------------
# End of Lesson
# -------------------------------
