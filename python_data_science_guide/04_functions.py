"""
04 - Functions
==============

Run:
    python3 python_data_science_guide/04_functions.py

Functions package logic into reusable blocks. In data science, functions help
you clean, transform, and analyze data consistently.
"""

# -----------------------------------------------------------------------------
# 1) DEFINING AND CALLING FUNCTIONS
# -----------------------------------------------------------------------------
print("=== Basic functions ===")

def greet(name):
    """Return a greeting message."""
    return f"Hello, {name}!"

message = greet("Vikas")
print(message)
print(greet.__doc__)  # docstring describes the function


# -----------------------------------------------------------------------------
# 2) PARAMETERS AND RETURN VALUES
# -----------------------------------------------------------------------------
print("\n=== Parameters and returns ===")

def add(a, b):
    return a + b

print(add(3, 4))

# A function can return multiple values (as a tuple).
def min_max(values):
    return min(values), max(values)

low, high = min_max([10, 5, 8, 20])
print("Low:", low, "High:", high)

# If no return is written, Python returns None.
def show(value):
    print("Showing:", value)

result = show(42)
print("Returned:", result)


# -----------------------------------------------------------------------------
# 3) DEFAULT ARGUMENTS
# -----------------------------------------------------------------------------
print("\n=== Default arguments ===")

def power(base, exponent=2):
    return base ** exponent

print(power(5))      # uses default exponent=2
print(power(5, 3))   # overrides default


# -----------------------------------------------------------------------------
# 4) KEYWORD ARGUMENTS
# -----------------------------------------------------------------------------
print("\n=== Keyword arguments ===")

def describe_person(name, age, city="Unknown"):
    return f"{name}, {age}, from {city}"

print(describe_person("Asha", 30))
print(describe_person(age=30, name="Asha", city="Pune"))  # order doesn't matter


# -----------------------------------------------------------------------------
# 5) *ARGS AND **KWARGS
# -----------------------------------------------------------------------------
print("\n=== *args and **kwargs ===")

def average(*numbers):
    # *numbers collects positional args into a tuple
    if not numbers:
        return 0
    return sum(numbers) / len(numbers)

print(average(10, 20, 30))
print(average(5, 15))

def build_profile(**info):
    # **info collects keyword args into a dict
    return info

print(build_profile(name="Ravi", role="Analyst", experience=2))


# -----------------------------------------------------------------------------
# 6) SCOPE - where variables live
# -----------------------------------------------------------------------------
print("\n=== Scope ===")
x = "global"

def demo_scope():
    x = "local"  # different variable, only inside function
    print("Inside:", x)

demo_scope()
print("Outside:", x)

# Prefer passing values in and returning values out, instead of relying on globals.


# -----------------------------------------------------------------------------
# 7) LAMBDA FUNCTIONS
# -----------------------------------------------------------------------------
# Small anonymous functions. Handy for short operations.
print("\n=== Lambda ===")
square = lambda n: n * n
print(square(6))

students = [
    {"name": "Asha", "marks": 85},
    {"name": "Ravi", "marks": 91},
    {"name": "Meena", "marks": 78},
]
# Sort by marks
by_marks = sorted(students, key=lambda s: s["marks"], reverse=True)
print(by_marks)


# -----------------------------------------------------------------------------
# 8) PRACTICAL DATA SCIENCE HELPERS
# -----------------------------------------------------------------------------
print("\n=== Data helpers ===")

def clean_number(value):
    """Convert value to float; return None for invalid/missing values."""
    if value is None:
        return None
    if isinstance(value, (int, float)):
        return float(value)
    text = str(value).strip()
    if text == "" or text.lower() in {"na", "n/a", "null", "none", "unknown"}:
        return None
    try:
        return float(text)
    except ValueError:
        return None


def clean_column(values):
    """Clean a list of values and return valid floats."""
    cleaned = []
    for v in values:
        num = clean_number(v)
        if num is not None:
            cleaned.append(num)
    return cleaned


def summarize(values):
    """Return basic summary stats for numeric data."""
    cleaned = clean_column(values)
    if not cleaned:
        return {"count": 0, "mean": None, "min": None, "max": None}
    return {
        "count": len(cleaned),
        "mean": sum(cleaned) / len(cleaned),
        "min": min(cleaned),
        "max": max(cleaned),
    }


raw_data = ["10", "20", "N/A", "", "30", "bad", None, "40"]
print("Raw:", raw_data)
print("Cleaned:", clean_column(raw_data))
print("Summary:", summarize(raw_data))


# -----------------------------------------------------------------------------
# EXERCISES
# -----------------------------------------------------------------------------
print("\n=== Exercises ===")
print("1. Write a function is_even(n) that returns True/False.")
print("2. Write a function celsius_to_fahrenheit(c) -> c * 9/5 + 32.")
print("3. Write a function that takes a list of names and returns names longer than 4 chars.")
print("4. Write a function that returns the average of a numeric list, ignoring None.")

def is_even(n):
    return n % 2 == 0

def celsius_to_fahrenheit(c):
    return c * 9 / 5 + 32

def long_names(names):
    return [n for n in names if len(n) > 4]

def safe_average(values):
    valid = [v for v in values if isinstance(v, (int, float))]
    return sum(valid) / len(valid) if valid else None

print("Solution 1:", is_even(10), is_even(7))
print("Solution 2:", celsius_to_fahrenheit(0), celsius_to_fahrenheit(100))
print("Solution 3:", long_names(["Asha", "Ravi", "Meena", "Om"]))
print("Solution 4:", safe_average([10, None, 20, 30, None]))
