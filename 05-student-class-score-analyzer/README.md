# Student Class Score Analyzer

## Project Overview

The Student Class Score Analyzer is a Python command-line application that processes student examination scores across multiple classes.

It calculates individual class statistics and overall school performance while validating student scores to ensure that invalid records are excluded from the calculations.

## Features

- Processes multiple classes and their students using nested lists.
- Retrieves student names and scores using list indexing.
- Validates examination scores.
- Accepts valid scores between 0 and 100.
- Identifies students who pass or fail.
- Calculates individual class statistics.
- Calculates overall school statistics.
- Handles classes with no valid student scores without division-by-zero errors.
- Uses nested `while` loops to process student records.

## Score Classification

| Score | Classification |
|---|---|
| 50–100 | Pass |
| 0–49 | Fail |
| Below 0 | Invalid |
| Above 100 | Invalid |

Invalid scores are excluded from student counts, total scores, averages, pass counts and failure counts.

## Technologies Used

- Python 3

## How to Run

1. Clone or download this repository.
2. Open the project directory in your terminal.
3. Navigate into the project folder:

   ```powershell
   cd 05-student-class-score-analyzer
   ```

4. Run the application:

   ```powershell
   py score_analyzer.py
   ```

## Programming Concepts Demonstrated

- Lists and nested lists
- List indexing
- Nested `while` loops
- Conditional statements (`if`, `else`)
- Comparison operators
- Counters and accumulators
- Input/data validation
- `continue` statements
- Average calculations
- Error handling through conditional checks

## Project Structure

```text
05-student-class-score-analyzer/
│
├── README.md
└── score_analyzer.py
```

## Learning Objective