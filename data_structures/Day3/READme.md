# Day 3: Loops in Python

Welcome to **Day 3** of our mini Python course! Today, we are learning about **loops** in Python and how to use them effectively to process lists and other sequences.

---

## 📝 Focus for Day 3

In Day 3, we will:

1. **Learn different types of loops**:
   - **`for i in range()`** – loop a specific number of times using a counter.
   - **`for item in iterable`** – loop over elements directly from a list, string, or other iterable.
   - **`while` loop** – loop while a condition is `True`.
   - **`enumerate()`** – loop over elements with their index for more control.

2. **Combine loops with conditions**:
   - Filter values, perform calculations, or skip certain elements.
   - Work with both numbers and strings inside lists.

3. **Problem-solving with loops**:
   - Use loops to iterate through lists and manipulate data.
   - Handle edge cases like strings inside numeric lists.

4. **Commenting your code**:
   - Write **clear comments** for important steps in your code.
   - **Don’t over-comment** every single line; only explain the logic or tricky parts.
   - Use **docstrings** for functions to describe input, output, and purpose.

---

## 🔹 Problem Set for Day 3

### **1. Linear Search**
Create a function that searches for a value in a list and returns its index if found, otherwise return `-1`.  

**Hint:** Use a `for` loop and `range()`.

---

### **2. Find Negative Numbers**
Create a function that loops through a list and **adds all negative numbers** to a new list. Return that list.  

**Hint:** Use `for item in list:` and an `if` condition to check if a number is negative.

---

### **3. Subtract Index from Numbers**
Create a function that loops through a list and **subtracts the index from the number** if the element is a number. If the element is a string, ignore it. Return the modified list.  

**Example:**  
Input: `[10, 'a', 5, -2]`  
Output: `[10-0, 'a', 5-2, -2-3] → [10, 'a', 3, -5]`  

**Hint:** Use `enumerate()` to get both index and value.

---

## 🎯 Tips
- Remember to use **loops efficiently**.  
- Test your loops with **different types of lists** (numbers, strings, empty lists).  
- Think about **edge cases**: empty lists, lists with only strings, or negative numbers only.  
- **Comment your code** to explain your thinking, but don’t write a comment for every line.  
- Use **docstrings** for all functions to explain what they do and what they return.

---

Keep practicing! By the end of today, you’ll be confident using loops to iterate through data, perform calculations, and document your code clearly.
