# Lab 4 – Python Programs

Install the required libraries:

```bash
pip install numpy pandas
```

Run a program with `python FPL19.py`, `python FPL20.py`, or `python FPL21.py`.

## FPL19.py – NumPy Array Analyzer

Finds the maximum, minimum and mean, prints elements at indices 1, 3, 5, ... and adds 5 to every element.

### Sample 1
Input:
```text
5
1 2 3 4 5
```
Output:
```text
Maximum: 5
Minimum: 1
Mean: 3.00
Elements at indices 1, 3, 5, ...: [2 4]
Array after adding 5: [ 6  7  8  9 10]
```

### Sample 2
Input:
```text
4
-8 -3 -10 -5
```
Output:
```text
Maximum: -3
Minimum: -10
Mean: -6.50
Elements at indices 1, 3, 5, ...: [ -3  -5]
Array after adding 5: [-3  2 -5  0]
```

### Sample 3
Input:
```text
3
0 10 0
```
Output:
```text
Maximum: 10
Minimum: 0
Mean: 3.33
Elements at indices 1, 3, 5, ...: [10]
Array after adding 5: [ 5 15  5]
```

## FPL20.py – Pandas Filtering and Sorting

A student is eligible if marks are at least 60 and attendance is at least 75. The program sorts eligible students by marks (highest first) and by name when marks are equal.

### Sample 1
Input:
```text
4
Aman 80 90
Riya 92 85
Dev 65 80
Maya 55 95
```
Output:
```text
Name  Marks  Attendance
Riya   92.0        85.0
Aman   80.0        90.0
Dev    65.0        80.0
Total Eligible Students: 3
```

### Sample 2
Input:
```text
3
Aman 59 90
Riya 80 70
Dev 45 60
```
Output:
```text
No Eligible Students
```

### Sample 3
Input:
```text
4
Zara 85 80
Aman 85 90
Karan 75 75
Meera 85 85
```
Output:
```text
Name  Marks  Attendance
Aman   85.0        90.0
Meera  85.0        85.0
Zara   85.0        80.0
Karan  75.0        75.0
Total Eligible Students: 4
```

## FPL21.py – Missing Values and Category Average

The program treats `NA` as a missing value, fills it with the mean for that category, prints the number of values filled and each category's average, then saves the data in `cleaned_data.csv`. Each category must have at least one available value.

### Sample 1
Input:
```text
6
Fruit 10
Fruit NA
Fruit 20
Grain 30
Grain NA
Vegetable 15
```
Output:
```text
Missing values filled: 2
Category averages:
Fruit: 15.00
Grain: 30.00
Vegetable: 15.00
Cleaned data saved to cleaned_data.csv
```

### Sample 2
Input:
```text
4
A 10
A 20
B 5
B 15
```
Output:
```text
Missing values filled: 0
Category averages:
A: 15.00
B: 10.00
Cleaned data saved to cleaned_data.csv
```

### Sample 3
Input:
```text
5
Z 8
A 4
Z NA
A 6
M 12
```
Output:
```text
Missing values filled: 1
Category averages:
A: 5.00
M: 12.00
Z: 8.00
Cleaned data saved to cleaned_data.csv
```

## CSV files

- `sample_data.csv` contains the input records for FPL21 Sample 1.
- `cleaned_data.csv` contains the result after filling the missing values.

## Student Details

**Name:** Saksham Yadav  
**Course:** B.Tech Computer Science and Engineering  
**University:** K.R. Mangalam University

## Contact

- **GitHub:** [Saksham-ydv](https://github.com/Saksham-ydv)
- **LinkedIn:** [Saksham Yadav](https://www.linkedin.com/in/saksham-yadav-0a0970419/)
- **College Email:** 2601010017@krmu.edu.in
- **Personal Email:** sakshamydv2008@gmail.com
