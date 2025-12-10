# -------------------------------
# Day 3 Problem Set: While Loops
# -------------------------------

# 1. Countdown Timer
def countdown(n):
    """
    Docstring for countdown
    
    Create a function that prints numbers counting down from n to 0 using a while loop.
    
    Pseudocode:
    1. While n is greater than or equal to 0
    2. Print n
    3. Decrease n by 1
    """
    pass


# 2. Sum Until Zero
def sum_until_zero():
    """
    Docstring for sum_until_zero
    
    Create a function that keeps asking the user to input numbers (int).
    Sum all numbers until the user inputs 0. Return the sum.
    
    Pseudocode:
    1. Initialize sum variable to 0
    2. Loop while True:
        a. Ask user for a number
        b. Convert input to int
        c. If number is 0, break the loop
        d. Otherwise, add the number to sum
    3. Return the sum
    """
    pass


# 3. Guess the Number Game
def guess_number(secret):
    """
    Docstring for guess_number
    
    Create a function where the user has to guess the secret number.
    Keep asking for guesses until the correct number is entered.
    
    Pseudocode:
    1. Loop while True:
        a. Ask the user to guess the number
        b. Convert input to int
        c. If guess equals secret, print success message and break
        d. If guess is lower than secret, print 'Too low'
        e. If guess is higher than secret, print 'Too high'
    """
    pass


# 4. Factorial Calculator
def factorial(n):
    """
    Docstring for factorial
    
    Create a function that calculates the factorial of a number using a while loop.
    Factorial of n is the product of all numbers from 1 to n.
    
    Pseudocode:
    1. Initialize result to 1
    2. Loop while n > 1:
        a. Multiply result by n
        b. Decrease n by 1
    3. Return result
    """
    pass


# 5. List Filter Until Condition
def collect_positives(lst):
    """
    Docstring for collect_positives
    
    Create a function that collects positive numbers from the list into a new list.
    Stop processing the list as soon as a negative number is encountered.
    
    Pseudocode:
    1. Initialize an empty list for positives
    2. Initialize index to 0
    3. While index < length of lst:
        a. If lst[index] is negative, break
        b. If lst[index] is positive, add to new list
        c. Increment index by 1
    4. Return new list
    """
    pass
