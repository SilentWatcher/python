"""
02 - Data Structures
====================

Run:
    python3 python_data_science_guide/02_data_structures.py

Data structures store collections of values. In data science, you'll constantly
work with rows, columns, records, categories, and mappings.
"""

# -----------------------------------------------------------------------------
# 1) LISTS - ordered, mutable (changeable), allows duplicates
# -----------------------------------------------------------------------------
print("=== Lists ===")
scores = [88, 92, 79, 95, 88]
print(scores)
print("First:", scores[0])      # indexing starts at 0
print("Last:", scores[-1])      # -1 means last item
print("Slice [1:4]:", scores[1:4])  # start included, end excluded

scores.append(100)              # add to end
print("After append:", scores)
scores[2] = 80                  # modify by index
print("After update:", scores)
removed = scores.pop()          # remove and return last item
print("Popped:", removed, "Now:", scores)

print("Length:", len(scores))
print("Sum:", sum(scores))
print("Min:", min(scores))
print("Max:", max(scores))
print("Average:", sum(scores) / len(scores))

# List can hold mixed types, but in data work keep types consistent when possible.
mixed = ["Alice", 25, True]
print("Mixed:", mixed)


# -----------------------------------------------------------------------------
# 2) TUPLES - ordered, immutable (cannot change after creation)
# -----------------------------------------------------------------------------
print("\n=== Tuples ===")
point = (10, 20)
print(point)
print(point[0])
# point[0] = 99  # TypeError: tuples don't support item assignment

# Useful for fixed records, like coordinates or RGB colors.
rgb = (255, 128, 0)
r, g, b = rgb  # unpacking
print("R,G,B:", r, g, b)


# -----------------------------------------------------------------------------
# 3) SETS - unordered, unique values only
# -----------------------------------------------------------------------------
print("\n=== Sets ===")
cities = ["Delhi", "Mumbai", "Delhi", "Pune", "Mumbai"]
unique_cities = set(cities)
print("Original:", cities)
print("Unique:", unique_cities)

a = {1, 2, 3, 4}
b = {3, 4, 5, 6}
print("Union:", a | b)        # all unique elements
print("Intersection:", a & b) # common elements
print("Difference:", a - b)   # in a but not b


# -----------------------------------------------------------------------------
# 4) DICTIONARIES - key: value mapping
# -----------------------------------------------------------------------------
# Dicts are like labeled records. Think of a row in a dataset.
print("\n=== Dictionaries ===")
student = {
    "name": "Vikas",
    "age": 25,
    "course": "Data Science",
    "scores": [88, 92, 79],
}

print(student)
print("Name:", student["name"])
print("Course:", student.get("course"))
print("Missing key with default:", student.get("grade", "N/A"))

student["grade"] = "A"        # add new key
student["age"] = 26           # update existing key
print("Updated:", student)

print("Keys:", list(student.keys()))
print("Values:", list(student.values()))
print("Items:", list(student.items()))

for key, value in student.items():
    print(f"  {key} -> {value}")


# -----------------------------------------------------------------------------
# 5) STRINGS AS SEQUENCES
# -----------------------------------------------------------------------------
print("\n=== String Sequence Operations ===")
text = "python"
print(text[0], text[-1])
print(text[0:3])      # pyt
print("py" in text)   # True
print(text.split("th"))


# -----------------------------------------------------------------------------
# 6) NESTED STRUCTURES - very common in real data
# -----------------------------------------------------------------------------
print("\n=== Nested Structures ===")
students = [
    {"name": "Asha", "marks": 85},
    {"name": "Ravi", "marks": 91},
    {"name": "Meena", "marks": 78},
]

for s in students:
    print(f"{s['name']} scored {s['marks']}")

# Calculate average marks
total = 0
for s in students:
    total += s["marks"]
average = total / len(students)
print(f"Class average: {average:.2f}")


# -----------------------------------------------------------------------------
# 7) MUTABLE VS IMMUTABLE
# -----------------------------------------------------------------------------
print("\n=== Mutable vs Immutable ===")
# Mutable: list, dict, set - can be changed in place.
# Immutable: int, float, str, tuple, bool - changes create new objects.

nums = [1, 2, 3]
nums_copy_ref = nums      # same object reference!
nums_copy_real = nums.copy()  # actual copy
nums.append(4)
print("nums:", nums)
print("ref copy changed too:", nums_copy_ref)
print("real copy unchanged:", nums_copy_real)


# -----------------------------------------------------------------------------
# EXERCISES
# -----------------------------------------------------------------------------
print("\n=== Exercises ===")
print("1. Create a list of 5 temperatures and print average, min, max.")
print("2. Given names with duplicates, produce unique sorted names.")
print("3. Create a dict for a product: name, price, quantity. Compute total value.")
print("4. From the students list, find who scored the highest.")

temps = [30, 32, 29, 35, 31]
print("Solution 1:", sum(temps) / len(temps), min(temps), max(temps))

names = ["Zara", "Amit", "Zara", "Neha", "Amit"]
print("Solution 2:", sorted(set(names)))

product = {"name": "Notebook", "price": 50, "quantity": 4}
print("Solution 3:", product["price"] * product["quantity"])

top = students[0]
for s in students:
    if s["marks"] > top["marks"]:
        top = s
print("Solution 4:", top)
