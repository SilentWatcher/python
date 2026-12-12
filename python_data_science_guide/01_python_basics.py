"""
01 - Python Basics
==================

Run:
    python3 python_data_science_guide/01_python_basics.py

This file covers the foundation you'll use everywhere in data science.
"""

# -----------------------------------------------------------------------------
# 1) COMMENTS
# -----------------------------------------------------------------------------
# A comment starts with #. Python ignores it.
# Comments explain WHY code exists, not just what it does.


# -----------------------------------------------------------------------------
# 2) VARIABLES
# -----------------------------------------------------------------------------
# A variable is a name that refers to a value.
name = "Vikas"
age = 25
height_cm = 172.5
is_learning = True

print("=== Variables ===")
print(name, age, height_cm, is_learning)

# Python is dynamically typed: you don't declare types, but values still have types.
print(type(name))        # str
print(type(age))         # int
print(type(height_cm))   # float
print(type(is_learning)) # bool


# -----------------------------------------------------------------------------
# 3) BASIC DATA TYPES
# -----------------------------------------------------------------------------
# int     - whole numbers: 0, -10, 42
# float   - decimal numbers: 3.14, -0.5
# str     - text: "hello"
# bool    - True or False
# None    - represents "no value"

missing_value = None  # common concept in data: missing/unknown
print("\n=== Types ===")
print("missing_value:", missing_value, type(missing_value))


# -----------------------------------------------------------------------------
# 4) OPERATORS
# -----------------------------------------------------------------------------
a = 10
b = 3

print("\n=== Arithmetic Operators ===")
print("a + b =", a + b)   # addition
print("a - b =", a - b)   # subtraction
print("a * b =", a * b)   # multiplication
print("a / b =", a / b)   # division (always float)
print("a // b =", a // b) # floor division
print("a % b =", a % b)   # remainder/modulus
print("a ** b =", a ** b) # power

print("\n=== Comparison Operators ===")
# Comparisons return bool values - essential for filtering data.
print(a == b)  # equal
print(a != b)  # not equal
print(a > b)   # greater than
print(a < b)   # less than
print(a >= 10) # greater or equal
print(b <= 3)  # less or equal

print("\n=== Logical Operators ===")
has_python = True
has_math = False
print(has_python and has_math) # both must be True
print(has_python or has_math)  # at least one True
print(not has_math)            # flips True/False


# -----------------------------------------------------------------------------
# 5) TYPE CONVERSION (CASTING)
# -----------------------------------------------------------------------------
# Data often comes as strings from files/user input. Convert carefully.
print("\n=== Type Conversion ===")
num_str = "42"
num_int = int(num_str)
num_float = float(num_str)
print(num_str, type(num_str))
print(num_int, type(num_int))
print(num_float, type(num_float))

# bool conversion: empty/zero values are False, most others are True.
print(bool(0), bool(1), bool(""), bool("hello"))


# -----------------------------------------------------------------------------
# 6) STRINGS
# -----------------------------------------------------------------------------
# Strings are text. In data science, column names, categories, and text data are strings.
print("\n=== Strings ===")
first = "Data"
second = "Science"
full = first + " " + second  # concatenation
print(full)
print("Length:", len(full))
print("Upper:", full.upper())
print("Lower:", full.lower())
print("Replace:", full.replace("Science", "Analysis"))
print("Starts with Data?", full.startswith("Data"))

# f-strings are the clean way to format text.
score = 91.4567
print(f"{name} scored {score:.2f} in {full}")
# .2f means format float with 2 decimal places.


# -----------------------------------------------------------------------------
# 7) USER INPUT
# -----------------------------------------------------------------------------
# input() always returns a string. Uncomment to try interactively.
# user_name = input("Enter your name: ")
# print(f"Hello, {user_name}!")


# -----------------------------------------------------------------------------
# 8) COMMON MISTAKES
# -----------------------------------------------------------------------------
print("\n=== Common Mistakes ===")
# Mistake: "10" + 5  -> TypeError. Fix by converting.
print(int("10") + 5)

# Mistake: using = when you mean ==
x = 5      # assignment
print(x == 5)  # comparison

# Mistake: variable names are case-sensitive.
value = 1
Value = 2
print(value, Value)  # different variables


# -----------------------------------------------------------------------------
# EXERCISES
# -----------------------------------------------------------------------------
print("\n=== Exercises ===")
print("1. Create variables for your city, favorite number, and whether you like Python.")
print("2. Calculate the area of a circle with radius 7. Use pi = 3.14159.")
print("3. Convert the string '3.14' to float and multiply by 2.")
print("4. Make an f-string: 'My name is ___ and I am ___ years old.'")

# Example solutions (try yourself first!)
city = "Delhi"
favorite_number = 7
likes_python = True
radius = 7
pi = 3.14159
area = pi * radius ** 2
print(f"Solution 2 - Circle area: {area:.2f}")
print(f"Solution 3 - {float('3.14') * 2}")
print(f"Solution 4 - My name is {name} and I am {age} years old.")
