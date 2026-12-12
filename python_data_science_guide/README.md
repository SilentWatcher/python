# Python for Data Science - Beginner Guide

This folder is a practical, runnable guide for learning **Python from scratch** with a path toward **data science**.

## How to use this guide

1. Run files in order, starting at `01_python_basics.py`.
2. Read the comments, then run the code.
3. Change values and experiment - that's how you learn.
4. Do the exercises at the bottom of each file.

## Run a file

Use `python3` on this system:

```bash
python3 python_data_science_guide/01_python_basics.py
```

If you want `python` to work too:

```bash
sudo apt install python-is-python3
```

## Learning path

| File | Topic | Why it matters for data science |
|---|---|---|
| `01_python_basics.py` | Variables, types, operators, input/output | Every calculation and dataset value uses these |
| `02_data_structures.py` | Lists, tuples, sets, dicts, strings | Data is stored and organized in these structures |
| `03_control_flow.py` | if/elif/else, loops, comprehensions | Filtering, cleaning, and transforming data |
| `04_functions.py` | Functions, arguments, return, lambda, scope | Reusable data-processing logic |
| `05_files_and_errors.py` | Files, CSV, JSON, try/except | Real data comes from files and can be messy |
| `06_oop_basics.py` | Classes and objects | Useful for understanding libraries and building tools |
| `07_numpy_basics.py` | NumPy arrays and math | Fast numerical computing foundation |
| `08_pandas_basics.py` | DataFrames, filtering, grouping | Core tool for tabular data analysis |
| `09_visualization.py` | Matplotlib charts | Seeing patterns in data |
| `10_mini_data_science_project.py` | Small end-to-end analysis | Puts everything together |

## Install data science packages

Files 01-06 use only Python's standard library. For 07-10, install:

```bash
python3 -m pip install --upgrade pip
python3 -m pip install numpy pandas matplotlib
```

If `pip` is missing:

```bash
sudo apt install python3-pip
```

## Recommended practice routine

- **Day 1-2:** 01, 02
- **Day 3:** 03, 04
- **Day 4:** 05, 06
- **Day 5:** 07
- **Day 6:** 08
- **Day 7:** 09, 10

## Tips

- Errors are normal. Read the last line of the traceback first.
- Print intermediate values when debugging.
- Keep a small `scratch.py` for experiments.
- After finishing this guide, learn: Jupyter Notebook, SQL, statistics, scikit-learn.
