# Problem Set: String Methods & string Module

# 1. Convert number to letters
def turn_num_to_letters(num: int):
    """
    Docstring for turn_num_to_letters
    
    Create a function that changes a number passed as an argument
    to a string of letters. For example, 1 -> 'A', 2 -> 'B', ..., 26 -> 'Z'.
    Hint: use the string module.
    """
    pass


# 2. Remove punctuation from a string
def remove_punctuation(s: str):
    """
    Docstring for remove_punctuation
    
    Create a function that removes all punctuation from a string.
    Hint: use string.punctuation and str.replace or a comprehension.
    """
    pass


# 3. Count vowels in a string
def count_vowels(s: str):
    """
    Docstring for count_vowels
    
    Create a function that counts how many vowels (a, e, i, o, u) 
    are in the string. Ignore case.
    Hint: use str.lower() and str.count() or a comprehension.
    """
    pass


# 4. Check if a string is a palindrome
def is_palindrome(s: str):
    """
    Docstring for is_palindrome
    
    Create a function that checks if a string reads the same forwards
    and backwards. Ignore case and punctuation.
    Hint: use string.punctuation, str.lower(), and slicing.
    """
    pass


# 5. Count uppercase letters in a string
def count_uppercase(s: str):
    """
    Docstring for count_uppercase
    
    Create a function that counts the number of uppercase letters
    in the string.
    Hint: use str.isupper() in a loop or comprehension.
    """
    pass


# 6. Normalize whitespace in a string
def normalize_whitespace(s: str):
    """
    Docstring for normalize_whitespace
    
    Create a function that removes extra spaces, ensures only single
    spaces between words, and strips leading/trailing spaces.
    Hint: use str.split() and str.join().
    """
    pass


# 7. Extract digits from a string
def extract_digits(s: str):
    """
    Docstring for extract_digits
    
    Create a function that returns a string containing only the digits
    from the input string.
    Hint: use str.isdigit() in a comprehension.
    """
    pass


# 8. Convert a string to Pig Latin
def to_pig_latin(word: str):
    """
    Docstring for to_pig_latin
    
    Convert a single word to Pig Latin:
    - Move the first letter to the end and add 'ay'
    - Preserve the case of the original word
    Hint: use string slicing and str.upper()/str.lower()
    """
    pass
