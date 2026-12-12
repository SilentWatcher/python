"""
03 - Control Flow
=================

Run:
    python3 python_data_science_guide/03_control_flow.py

Control flow decides what code runs and how many times. In data science,
this is how you filter rows, clean values, and apply rules.
"""

# -----------------------------------------------------------------------------
# 1) IF / ELIF / ELSE
# -----------------------------------------------------------------------------
print("=== if/elif/else ===")
marks = 82

if marks >= 90:
    grade = "A"
elif marks >= 75:
    grade = "B"
elif marks >= 60:
    grade = "C"
else:
    grade = "Needs improvement"

print(f"Marks: {marks}, Grade: {grade}")

# Indentation matters in Python. Use 4 spaces.


# -----------------------------------------------------------------------------
# 2) TRUTHY / FALSY VALUES
# -----------------------------------------------------------------------------
print("\n=== Truthy/Falsy ===")
# Falsy: False, None, 0, 0.0, "", [], {}, set()
# Most other values are truthy.
values = [0, 1, "", "text", [], [1, 2], None, True]
for v in values:
    if v:
        print(f"{v!r:>10} -> truthy")
    else:
        print(f"{v!r:>10} -> falsy")


# -----------------------------------------------------------------------------
# 3) FOR LOOPS
# -----------------------------------------------------------------------------
print("\n=== for loops ===")
fruits = ["apple", "banana", "cherry"]
for fruit in fruits:
    print(fruit)

# range(start, stop, step) - stop is excluded
print("range(5):", list(range(5)))
print("range(1, 6):", list(range(1, 6)))
print("range(0, 10, 2):", list(range(0, 10, 2)))

total = 0
for i in range(1, 6):
    total += i
print("Sum 1..5:", total)

# enumerate gives index and value - useful when position matters.
for idx, fruit in enumerate(fruits, start=1):
    print(f"{idx}. {fruit}")


# -----------------------------------------------------------------------------
# 4) WHILE LOOPS
# -----------------------------------------------------------------------------
print("\n=== while loops ===")
count = 3
while count > 0:
    print("Countdown:", count)
    count -= 1
print("Go!")

# Be careful: while loops can run forever if condition never becomes False.


# -----------------------------------------------------------------------------
# 5) BREAK AND CONTINUE
# -----------------------------------------------------------------------------
print("\n=== break/continue ===")
# break stops the loop entirely.
for n in range(1, 10):
    if n == 5:
        break
    print("break example:", n)

# continue skips current iteration and moves to next.
for n in range(1, 6):
    if n == 3:
        continue
    print("continue example:", n)


# -----------------------------------------------------------------------------
# 6) NESTED LOOPS
# -----------------------------------------------------------------------------
print("\n=== Nested loops ===")
for row in range(1, 4):
    for col in range(1, 4):
        print(f"({row},{col})", end=" ")
    print()  # new line after each row


# -----------------------------------------------------------------------------
# 7) LIST COMPREHENSIONS
# -----------------------------------------------------------------------------
# A compact way to build lists. Very common in Python data work.
print("\n=== Comprehensions ===")
nums = [1, 2, 3, 4, 5, 6]
squares = [n * n for n in nums]
evens = [n for n in nums if n % 2 == 0]
labels = ["even" if n % 2 == 0 else "odd" for n in nums]
print("Squares:", squares)
print("Evens:", evens)
print("Labels:", labels)

# Dict comprehension
square_map = {n: n * n for n in nums}
print("Square map:", square_map)


# -----------------------------------------------------------------------------
# 8) REAL DATA EXAMPLE - filtering and cleaning
# -----------------------------------------------------------------------------
print("\n=== Data cleaning example ===")
raw_ages = ["25", "30", "", "19", "unknown", "42", "-1"]
clean_ages = []

for value in raw_ages:
    if value == "":
        continue  # skip missing
    if not value.lstrip("-").isdigit():
        continue  # skip non-numeric like "unknown"
    age = int(value)
    if age < 0:
        continue  # skip invalid
    clean_ages.append(age)

print("Raw:", raw_ages)
print("Clean:", clean_ages)
print("Average clean age:", sum(clean_ages) / len(clean_ages))


# -----------------------------------------------------------------------------
# EXERCISES
# -----------------------------------------------------------------------------
print("\n=== Exercises ===")
print("1. Print numbers 1-20, but label multiples of 3 as 'Fizz'.")
print("2. Given a list of numbers, create a new list with only values > 50.")
print("3. Count how many vowels are in 'data science'.")
print("4. Build a dict mapping each word to its length from ['python', 'data', 'ml'].")

for n in range(1, 21):
    label = "Fizz" if n % 3 == 0 else str(n)
    print(label, end=" ")
print()

values = [10, 55, 23, 80, 49, 90]
print("Solution 2:", [v for v in values if v > 50])

text = "data science"
vowels = "aeiou"
count_vowels = 0
for ch in text.lower():
    if ch in vowels:
        count_vowels += 1
print("Solution 3:", count_vowels)

words = ["python", "data", "ml"]
print("Solution 4:", {w: len(w) for w in words})
