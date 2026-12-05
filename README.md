# Python Coursework 4 Submission

This repository contains five independent beginner Python scripts.

## Files
- `basic_functions.py` — defining and calling functions, parameters, return values, and input conversion.
- `calc_with_functions.py` — arithmetic functions, a `calculate()` dispatcher, and `ValueError` handling.
- `tuples_dicts.py` — tuples of grades stored in a dictionary, loops, averages, and an empty-tuple edge case.
- `data_processing.py` — list processing with `len()`, `sum()`, `min()`, `max()`, and list comprehension.
- `exception_demo.py` — raising and catching `ValueError`, a `finally` clause, and a general `Exception` handler.
- `sample_outputs.txt` — sample console output for the scripts.

## Running the scripts
Use Python 3 and run each file separately:
```bash
python basic_functions.py
python calc_with_functions.py
python tuples_dicts.py
python data_processing.py
python exception_demo.py
```

## What I learned

### Basic functions
I learned to define reusable functions with `def`, pass values through parameters, and return results. Separating tasks into functions makes code easier to read and reuse.

### Calculator with functions
I learned how to create a function that takes two numbers and a symbol for operation `calculate()`, use if/elif to call the correct operation function. A `ValueError` handler catches invalid number input, unsupported operators, and the error raised when dividing by zero.

### Tuples and dictionaries
I learned that tuples store ordered values and dictionaries store key-value pairs. The course name is the dictionary key and its tuple of grades is the value. Tuples are immutable and we can loop through a dictionary.

### Data processing
Define a function `get_average_grade(grades_tuple)` that takes a tuple of numeric grades and returns the average. Include a try/except to handle the case if the tuple is empty, an empty tuple causes division by zero, so `get_average_grade()` catches `ZeroDivisionError`, prints a warning, and returns `None`. The calling code checks for `None` before printing an average.

### Exception handling
I learned the difference between raising and catching exceptions. `safe_divide()` raises `ValueError` for a zero divisor, and the caller catches it and prints a useful message. The `finally` block runs regardless of whether an exception occurs. The generic `Exception` handler demonstrates catching an error caused by converting invalid text to an integer.

## Notes
The sample output is illustrative. `data_processing.py` uses a sample list of scores because no separate dataset or more specific processing requirements were provided. These files are independent and are run separately.
