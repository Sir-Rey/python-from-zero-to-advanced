# Project 8: Student record management system

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sir-Rey/python-from-zero-to-advanced/blob/main/notebooks/15-capstone-projects/08-student-records.ipynb)

## Problem statement

A department wants to add students, record scores, search and save everything, so that nothing is lost when the program closes.

## Learning objectives

- Design a program with classes.
- Save objects to a file and load them back.
- Keep the menu separate from the logic.

## Required concepts

Classes and dataclasses (Stage 07), JSON (Stage 05), custom exceptions (Stages 06 and 07).

## Requirements

1. A dataclass `Student` with `student_id`, `name` and `scores` (a dictionary of course and score), and an `average()` method that returns `None` when there are no scores.
2. A custom exception `RecordError`.
3. A class `RecordBook` with the methods below.
4. A text menu: add, score, list, quit. It saves after every change, and shows a message instead of crashing.

| Method | What it does |
|---|---|
| `add(student_id, name)` | Adds a student. A repeated ID is a `RecordError` |
| `set_score(student_id, course, score)` | Records a score. An unknown ID, or a score outside 0 to 100, is a `RecordError` |
| `search(text)` | Returns the students whose name contains the text, in any capitals |
| `save(path)` | Writes everything to a JSON file |
| `load(path)` | A class method that returns a `RecordBook`. If there is no file, it is empty |

## Step-by-step guidance

1. Write `Student` and test `average`.
2. Write `RecordBook` with a dictionary of students, using the ID as the key.
3. For `save`, turn each student into a dictionary with `asdict`. For `load`, use `Student(**data)`.
4. Write the menu last. It should only ask questions and call `RecordBook`.

## Expected output

```text
add, score, list or quit? add
ID: S1
Name: Ama Mensah
add, score, list or quit? score
ID: S1
Course: Genetics
Score: 140
Problem: score must be from 0 to 100
add, score, list or quit? list
S1 Ama Mensah: no scores
add, score, list or quit? quit
```

## Your program

```python exercise
import json
from dataclasses import asdict, dataclass, field
from pathlib import Path


class RecordError(Exception):
    """A change that the record book can't make."""


@dataclass
class Student:
    student_id: str
    name: str
    scores: dict = field(default_factory=dict)

    def average(self):
        """Return the average score, or None."""
        # Replace this line with your code
        return None
```

## Testing

```python exercise
book = RecordBook()
book.add("S1", "Ama Mensah")
book.add("S2", "Kofi Boateng")
book.set_score("S1", "Genetics", 80)
book.set_score("S1", "Statistics", 70)
assert [student.student_id for student in book.search("ama")] == ["S1"]
assert book.search("ama")[0].average() == 75
assert book.search("kofi")[0].average() is None

book.save(Path("test_records.json"))
again = RecordBook.load(Path("test_records.json"))
assert again.search("ama")[0].average() == 75
assert RecordBook.load(Path("no_such_file.json")).search("") == []

for action in [
    lambda: book.add("S1", "Someone Else"),
    lambda: book.set_score("S9", "Genetics", 50),
    lambda: book.set_score("S1", "Genetics", 101),
]:
    try:
        action()
        print("Should have failed")
    except RecordError:
        pass
print("All tests passed")
```

Use invented names while practising. Real student records are private, and should never go on GitHub.

## Extension challenges

- Add removing a student, with an "Are you sure?" question.
- Export a class list to CSV.
- Show the highest average in each course.

[← Previous project](07-csv-analyser.md) | [All projects](../README.md) | [Next project →](09-file-organiser.md)
