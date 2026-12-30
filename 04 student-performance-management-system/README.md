# Student Performance Management System

## Project Overview

The Student Performance Management System is a Python program that processes student examination scores across multiple classes.

It calculates individual class performance and generates an overall school performance report.

The program also handles invalid scores and supports a special stop value to terminate processing.

## Features

- Processes multiple classes and their students.
- Calculates the total number of students in each class.
- Calculates total examination scores.
- Calculates class averages.
- Counts students who passed and failed.
- Calculates overall school performance.
- Skips invalid examination scores.
- Supports a special termination value (`-999`).

## Python Concepts Demonstrated

This project demonstrates practical knowledge of:

- Variables and data types.
- Nested lists.
- List indexing.
- Nested `while` loops.
- Conditional statements (`if`, `else`).
- Comparison operators.
- Counters and accumulators.
- `break` and `continue` statements.
- Boolean variables and flags.
- Input validation.
- Arithmetic operations.

## Grading Rules

| Score | Result |
|---|---|
| 50–100 | Pass |
| 0–49 | Fail |
| Below 0 or above 100 | Invalid score; skipped |
| -999 | Stop processing |

## Project Structure

```text
04 student-performance-management-system/
│
├── README.md
└── student_performance.py
```

## How to Run the Program

1. Make sure Python is installed.
2. Open your terminal.
3. Navigate to the project directory.
4. Run:

```bash
py student_performance.py
```

## Sample School Report

With the sample student records included in the program:

| Metric | Result |
|---|---:|
| Total Students | 6 |
| Total Score | 385 |
| School Average | 64.17 |
| Students Passed | 4 |
| Students Failed | 2 |

## What I Learned

Through this project, I developed a better understanding of nested loops, loop control, counters, accumulators, and data validation.

I also learned how to distinguish between class-level and school-level calculations, manage loop termination, and prevent division-by-zero errors.

## Author
Chikwe Solomon
Python Beginner Projects Portfolio

**Project Number:** 04