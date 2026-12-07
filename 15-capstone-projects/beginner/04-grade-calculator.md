# Project 4: Student grade calculator

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sir-Rey/python-from-zero-to-advanced/blob/main/notebooks/15-capstone-projects/04-grade-calculator.ipynb)

## Problem statement

A lecturer has assignment, midterm and exam scores for each student. Build a program that works out the final score, gives a letter grade and prints a ranked class list.

## Learning objectives

- Work with nested data.
- Calculate a weighted average.
- Build a report from several small functions.

## Required concepts

Dictionaries, nested data and sorting (Stage 03), functions and `key` (Stage 04).

## Requirements

1. The assignment counts for 30%, the midterm for 20% and the exam for 50%.
2. `final_score(scores)` returns the weighted score, rounded to 1 decimal place.
3. `letter_grade(score)` returns A (80 or more), B (70 or more), C (60 or more), D (50 or more) or F.
4. The report lists students from highest to lowest, then shows the class average and the number who passed (50 or more).

## Step-by-step guidance

1. Work out Ama's final score by hand, so you know the right answer: 0.30 x 80 + 0.20 x 70 + 0.50 x 90.
2. Write `final_score` by looping through `WEIGHTS.items()`.
3. Write `letter_grade`, with the highest grade first.
4. Build a list of `(name, score)` pairs, then sort it with a `key`.
5. Print the report, with aligned columns.

## Expected output

```text
Ama        83.0  A
Esi        66.0  C
Kofi       47.0  F
Class average: 65.3
Passed: 2 of 3
```

## Your program

```python exercise
WEIGHTS = {"assignment": 0.30, "midterm": 0.20, "exam": 0.50}

students = {
    "Kofi": {"assignment": 60, "midterm": 45, "exam": 40},
    "Ama": {"assignment": 80, "midterm": 70, "exam": 90},
    "Esi": {"assignment": 70, "midterm": 75, "exam": 60},
}


def final_score(scores):
    """Return the weighted score, rounded to 1 decimal place."""
    # Replace this line with your code
    return None
```

## Testing

```python exercise
assert final_score({"assignment": 80, "midterm": 70, "exam": 90}) == 83.0
assert final_score({"assignment": 0, "midterm": 0, "exam": 0}) == 0
assert letter_grade(80) == "A"
assert letter_grade(79.9) == "B"
assert letter_grade(50) == "D"
assert letter_grade(49.9) == "F"
print("All tests passed")
```

The tests use scores right at the edge of each grade, because that is where mistakes hide.

## Extension challenges

- Check that the weights add up to 1, using `math.isclose`.
- Handle a student who missed the midterm. What would be fair?
- Print a bar of `#` for the number of students with each grade.

[← Previous project](03-guessing-game.md) | [All projects](../README.md) | [Next project →](05-data-summary.md)
