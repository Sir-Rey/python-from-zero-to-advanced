# Lesson 6: Better tests

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sir-Rey/python-from-zero-to-advanced/blob/main/notebooks/10-development-tools/06-better-tests.ipynb)

## Learning objectives

- Share test data with fixtures.
- Test code that uses files.
- Replace slow or unpredictable parts.
- Tell unit tests from integration tests.

## Introduction

Simple functions are easy to test. Real programs read files, use today's date and download data. This lesson shows how to test those too.

## The idea in plain English

- A **unit test** checks one brick.
- An **integration test** checks that the bricks make a wall.
- A **fixture** is the prepared bench on which each test begins.

## Why it matters

Every part can work alone while the whole fails, for example because one function returns text and the next expects numbers.

## A helper for this lesson

```python
import subprocess
import sys
from pathlib import Path


def run_tests(code, *options):
    """Save the code as a test file, run pytest, and return the last line."""
    Path("test_lesson.py").write_text(code, encoding="utf-8")
    command = [sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider", "test_lesson.py", *options]
    report = subprocess.run(command, capture_output=True, text=True).stdout
    return report.strip().splitlines()[-1].split(" in ")[0]


print(run_tests("def test_example():\n    assert 1 + 1 == 2\n"))
```

Output:

```text
1 passed
```

In VS Code, just write the code in a file and use the Testing panel.

## Fixtures

```python continue
print(run_tests('''
import pytest


@pytest.fixture
def plots():
    return [{"name": "A", "t": 4.2}, {"name": "B", "t": 5.0}]


def test_best(plots):
    assert max(plots, key=lambda plot: plot["t"])["name"] == "B"


def test_changes_do_not_leak(plots):
    plots.clear()
    assert plots == []


def test_still_two(plots):
    assert len(plots) == 2
'''))
```

Output:

```text
3 passed
```

A test that has a parameter called `plots` receives the fixture's result. Each test gets a **fresh** copy, so one test can't spoil another.

## Testing with files

```python continue
print(run_tests('''
import csv


def count_rows(path):
    with open(path, newline="", encoding="utf-8") as file:
        return len(list(csv.DictReader(file)))


def test_count_rows(tmp_path):
    path = tmp_path / "trial.csv"
    path.write_text("plot,yield\\n1,4.2\\n2,3.9\\n", encoding="utf-8")
    assert count_rows(path) == 2


def test_header_only(tmp_path):
    path = tmp_path / "empty.csv"
    path.write_text("plot,yield\\n", encoding="utf-8")
    assert count_rows(path) == 0
'''))
```

Output:

```text
2 passed
```

`tmp_path` is a built-in fixture: an empty temporary folder for each test. Your real data is never touched.

## Testing printed output

```python continue
print(run_tests('''
def greet(name):
    print(f"Hello, {name}")


def test_greet(capsys):
    greet("Ama")
    assert capsys.readouterr().out == "Hello, Ama\\n"
'''))
```

Output:

```text
1 passed
```

`capsys` captures what was printed.

## Replacing parts of a program

### Typed input

```python continue
print(run_tests('''
def ask_height():
    return float(input("Height: "))


def test_ask_height(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda prompt: "158")
    assert ask_height() == 158
'''))
```

Output:

```text
1 passed
```

`monkeypatch` swaps something for the length of one test, then puts it back.

### A slow or unreliable function

```python continue
print(run_tests('''
from unittest.mock import Mock


def describe_weather(fetch, city):
    data = fetch(city)
    return f"{city}: {data['temp']} C"


def test_describe_weather():
    fake_fetch = Mock(return_value={"temp": 31})
    assert describe_weather(fake_fetch, "Tamale") == "Tamale: 31 C"
    fake_fetch.assert_called_once_with("Tamale")
'''))
```

Output:

```text
1 passed
```

A **mock** is a stand-in that gives a fixed answer and remembers how it was called. No internet needed. This is easy because `describe_weather` **receives** the function that fetches the data.

### Dates

```python continue
print(run_tests('''
from datetime import date


def days_since(sown, today=None):
    today = today or date.today()
    return (today - sown).days


def test_days_since():
    assert days_since(date(2026, 6, 1), today=date(2026, 6, 15)) == 14
'''))
```

Output:

```text
1 passed
```

A function that always uses the real date gives a different answer tomorrow. Let the date be passed in.

### Random numbers

```python continue
print(run_tests('''
import random


def pick_plots(plots, n, seed=None):
    return random.Random(seed).sample(plots, n)


def test_same_seed_same_plots():
    plots = list(range(100))
    assert pick_plots(plots, 5, seed=1) == pick_plots(plots, 5, seed=1)


def test_no_repeats():
    assert len(set(pick_plots(list(range(100)), 20, seed=2))) == 20
'''))
```

Output:

```text
2 passed
```

Test the **properties** of the result (no repeats, the right number) and not the exact values.

## An integration test

```python continue
print(run_tests('''
import csv
import json

import pytest


def load(path):
    with open(path, newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))


def clean(rows):
    return [{**row, "t": float(row["t"])} for row in rows if row["t"] != ""]


def summarise(rows):
    return {"plots": len(rows), "mean": sum(row["t"] for row in rows) / len(rows)}


def run_pipeline(source, target):
    target.write_text(json.dumps(summarise(clean(load(source)))), encoding="utf-8")


def test_whole_pipeline(tmp_path):
    source, target = tmp_path / "in.csv", tmp_path / "out.json"
    source.write_text("plot,t\\n1,4\\n2,\\n3,6\\n", encoding="utf-8")
    run_pipeline(source, target)
    result = json.loads(target.read_text(encoding="utf-8"))
    assert result == {"plots": 2, "mean": pytest.approx(5)}
'''))
```

Output:

```text
1 passed
```

It checks everything together: reading, cleaning, calculating and saving. Write many unit tests, and a few like this.

## How much is tested?

Install `pytest-cov`, then run `python -m pytest --cov=your_package`. It shows the percentage of lines that your tests run, called **coverage**. Low coverage is a warning. High coverage doesn't prove that the tests are good.

## Common mistakes

- **Tests that depend on each other**, or on the order they run in.
- **Tests that use your real data folder or the internet.**
- **Replacing so much with mocks** that nothing real is tested.

> **Coming from R?** Fixtures are like `withr` helpers, and `tmp_path` is like `withr::local_tempdir()`.

## Practical applications

Checking a complete image analysis on two tiny images before running it on 5,000.

## Exercises

**Level 1**

1. What does `tmp_path` give you?
2. Is a test of one formula a unit test or an integration test?

**Level 2**

3. Write a test for a function that saves a list to a file, one item per line.
4. Write a fixture that creates a small CSV file, and use it in two tests.

## Challenge

5. Write three unit tests and one integration test for your CSV analyser from Project 7.

## Summary

Use fixtures for setup and `tmp_path` for files. Pass in dates, seeds and fetchers, so that tests can control them.

## Further reading

- [pytest: Fixtures](https://docs.pytest.org/en/stable/how-to/fixtures.html)
- [unittest.mock](https://docs.python.org/3/library/unittest.mock.html)

[← Previous](05-testing-with-pytest.md) | [Stage overview](../README.md) | [Next: Logging and configuration →](07-logging-and-configuration.md)
