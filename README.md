# Lab 4 – Python Programming

Repository for the three Lab 4 assessment programs.

## Requirements

Install the required libraries:

```bash
pip install numpy pandas
```

Run each program from this folder:

```bash
python FPL19.py
python FPL20.py
python FPL21.py
```

---

## 1. FPL19 – NumPy Array Analyzer

Reads an integer array and:
- Displays maximum, minimum, and mean (mean to exactly two decimal places).
- Displays elements at indices 1, 3, 5, ... using slicing.
- Adds 5 to every element using a vectorized operation and displays the result.

Input: first line is `n`; second line contains `n` space-separated integers. Constraint: `2 <= n <= 100`.

### Sample 1
**Input**
```text
5
1 2 3 4 5
```
**Output**
```text
Maximum: 5
Minimum: 1
Mean: 3.00
Elements at indices 1, 3, 5, ...: [2 4]
Array after adding 5: [ 6  7  8  9 10]
```

### Sample 2 (negative numbers)
**Input**
```text
4
-8 -3 -10 -5
```
**Output**
```text
Maximum: -3
Minimum: -10
Mean: -6.50
Elements at indices 1, 3, 5, ...: [ -3  -5]
Array after adding 5: [-3  2 -5  0]
```

### Sample 3 (zero)
**Input**
```text
3
0 10 0
```
**Output**
```text
Maximum: 10
Minimum: 0
Mean: 3.33
Elements at indices 1, 3, 5, ...: [10]
Array after adding 5: [ 5 15  5]
```

---

## 2. FPL20 – Pandas Filtering and Sorting

Reads student records into a Pandas DataFrame. A student is eligible when marks are at least 60 and attendance is at least 75. Eligible students are sorted by marks in descending order; equal marks are sorted by name alphabetically. Displays eligible records and the total eligible count, or `No Eligible Students` if nobody qualifies.

Input: first line is `n`; next `n` lines contain `name marks attendance`. Names contain no spaces; marks and attendance are from 0 to 100.

### Sample 1 (eligible students)
**Input**
```text
4
Aman 80 90
Riya 92 85
Dev 65 80
Maya 55 95
```
**Output**
```text
Name  Marks  Attendance
Riya   92.0        85.0
Aman   80.0        90.0
Dev    65.0        80.0
Total Eligible Students: 3
```

### Sample 2 (no eligible students)
**Input**
```text
3
Aman 59 90
Riya 80 70
Dev 45 60
```
**Output**
```text
No Eligible Students
```

### Sample 3 (tied marks)
**Input**
```text
4
Zara 85 80
Aman 85 90
Karan 75 75
Meera 85 85
```
**Output**
```text
Name  Marks  Attendance
Aman   85.0        90.0
Meera  85.0        85.0
Zara   85.0        80.0
Karan  75.0        75.0
Total Eligible Students: 4
```

---

## 3. FPL21 – Missing-Value Cleaning and Group Summary

Reads category-value records into a Pandas DataFrame. The text `NA` represents a missing value. Converts the value column to numeric, fills each missing value with the mean of the available values in its category, displays the number of missing values filled, displays each category's final average in alphabetical category order with exactly two decimal places, and saves the cleaned records to `cleaned_data.csv`.

Each category must contain at least one non-missing value.

Input: first line is `n`; next `n` lines contain `category value`.

### Sample 1 (missing values)
**Input**
```text
6
Fruit 10
Fruit NA
Fruit 20
Grain 30
Grain NA
Vegetable 15
```
**Output**
```text
Missing values filled: 2
Category averages:
Fruit: 15.00
Grain: 30.00
Vegetable: 15.00
Cleaned data saved to cleaned_data.csv
```

### Sample 2 (no missing values)
**Input**
```text
4
A 10
A 20
B 5
B 15
```
**Output**
```text
Missing values filled: 0
Category averages:
A: 15.00
B: 10.00
Cleaned data saved to cleaned_data.csv
```

### Sample 3 (multiple categories)
**Input**
```text
5
Z 8
A 4
Z NA
A 6
M 12
```
**Output**
```text
Missing values filled: 1
Category averages:
A: 5.00
M: 12.00
Z: 8.00
Cleaned data saved to cleaned_data.csv
```

## CSV examples

- `sample_data.csv` contains the same records as FPL21 Sample 1 in CSV form for reference.
- `cleaned_data.csv` shows the corresponding cleaned records after the missing values are filled.
- FPL21 follows the assessment's console input format; it reads the `n` records from the terminal and writes the output file `cleaned_data.csv`.
