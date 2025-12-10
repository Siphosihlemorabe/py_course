import unittest
#TODO import all the functions and run the tests

class TestStringProblems(unittest.TestCase):

    # 1. turn_num_to_letters
    def test_turn_num_to_letters(self):
        self.assertEqual(turn_num_to_letters(1), 'A')
        self.assertEqual(turn_num_to_letters(26), 'Z')
        self.assertEqual(turn_num_to_letters(5), 'E')
        # Optional: test out-of-range numbers if you implement error handling
        # self.assertRaises(ValueError, turn_num_to_letters, 27)

    # 2. remove_punctuation
    def test_remove_punctuation(self):
        self.assertEqual(remove_punctuation("Hello, World!"), "Hello World")
        self.assertEqual(remove_punctuation("No punctuations"), "No punctuations")
        self.assertEqual(remove_punctuation("!@#$%^&*()"), "")

    # 3. count_vowels
    def test_count_vowels(self):
        self.assertEqual(count_vowels("Hello World"), 3)
        self.assertEqual(count_vowels("AEIOUaeiou"), 10)
        self.assertEqual(count_vowels("bcdfg"), 0)

    # 4. is_palindrome
    def test_is_palindrome(self):
        self.assertTrue(is_palindrome("racecar"))
        self.assertTrue(is_palindrome("RaceCar"))
        self.assertTrue(is_palindrome("A man, a plan, a canal, Panama"))
        self.assertFalse(is_palindrome("hello"))

    # 5. count_uppercase
    def test_count_uppercase(self):
        self.assertEqual(count_uppercase("Hello World!"), 2)
        self.assertEqual(count_uppercase("PYTHON"), 6)
        self.assertEqual(count_uppercase("python"), 0)

    # 6. normalize_whitespace
    def test_normalize_whitespace(self):
        self.assertEqual(normalize_whitespace("   Hello   World   "), "Hello World")
        self.assertEqual(normalize_whitespace("NoExtraSpaces"), "NoExtraSpaces")
        self.assertEqual(normalize_whitespace("   a   b   c   "), "a b c")

    # 7. extract_digits
    def test_extract_digits(self):
        self.assertEqual(extract_digits("a1b2c3"), "123")
        self.assertEqual(extract_digits("no digits"), "")
        self.assertEqual(extract_digits("2025 is the year"), "2025")

    # 8. to_pig_latin
    def test_to_pig_latin(self):
        self.assertEqual(to_pig_latin("Python"), "Ythonpay")
        self.assertEqual(to_pig_latin("apple"), "ppleaay")
        self.assertEqual(to_pig_latin("Banana"), "Ananabay")


if __name__ == "__main__":
    unittest.main()
