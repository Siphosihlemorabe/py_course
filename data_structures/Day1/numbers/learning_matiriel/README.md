# 🐍 Python Numerics for Beginners: Integers & Floats

Welcome to the first technical topic! In Python, when we talk about counting things or measuring things, we use **numbers**. Python primarily uses two main types for this: **Integers** and **Floats**.

---

## 1. Core Numeric Types

We'll focus on two types: whole numbers and numbers with decimals.

### A. Integers (`int`): Counting Things
An **Integer** (`int`) is simply a **whole number**—there are **no decimals**. Think of them for counting things you can't split up.

* **Examples:** `1`, `100`, `-5`, `0`
* **Use Case:** Number of students, loop counts.
* **Key Idea:** They are perfectly precise.


# Floats
### B. Floats (`float`): Measuring Things

A **Float** (short for "floating-point number") is any number that has a **decimal point**. Think of them for measurements, where precision matters.

* **Examples:** $3.14$ ($\pi$), $99.9$, $-0.5$
* **Use Case:** Price, temperature, exact distance.
* **Key Idea:** Floats represent real numbers but have a fixed level of precision (they can sometimes have tiny, unexpected inaccuracies in very complex calculations).

```python
price_of_coffee = 3.50  # This is a float
temperature = -10.5     # This is also a float
```
# Type casting
Python gives you the ability to ch