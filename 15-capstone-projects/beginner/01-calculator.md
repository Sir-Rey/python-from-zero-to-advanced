# Project 1: Simple calculator

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sir-Rey/python-from-zero-to-advanced/blob/main/notebooks/15-capstone-projects/01-calculator.ipynb)

## Problem statement

Build a calculator that takes two numbers and an operator, and shows the result. It must not crash when someone divides by zero.

## Learning objectives

- Split a program into a function that calculates and code that talks to the user.
- Handle a special case before it causes an error.

## Required concepts

Input and conversion (Stage 01), `if`/`elif` and `while` (Stage 02), functions and `return` (Stage 04).

## Requirements

1. A function `calculate(first, operator, second)` handles `+`, `-`, `*` and `/`.
2. Dividing by zero returns the text `"Cannot divide by zero"`.
3. An unknown operator returns the text `"Unknown operator"`.
4. The program keeps asking for calculations until the user types `quit`.

## Step-by-step guidance

1. Write `calculate` for `+` only, and run the first test.
2. Add the other operators. Check for zero **before** dividing.
3. Add the unknown operator. Where in the `if` chain does it belong?
4. Write the loop last, using `while True` and `break`. Check for `quit` before converting to a number.

## Expected output

```text
First number (or quit): 12
Operator (+ - * /): /
Second number: 5
Result: 2.4
First number (or quit): quit
Goodbye
```

## Your program

```python exercise
def calculate(first, operator, second):
    """Return the result, or a message if it can't be calculated."""
    # Replace this line with your code
    return None
```

## Testing

```python exercise
assert calculate(2, "+", 3) == 5
assert calculate(2, "-", 3) == -1
assert calculate(2, "*", 3) == 6
assert calculate(12, "/", 5) == 2.4
assert calculate(1, "/", 0) == "Cannot divide by zero"
assert calculate(1, "?", 2) == "Unknown operator"
print("All tests passed")
```

Also check by hand that `quit` ends the program.

## Extension challenges

- Add powers (`**`) and remainders (`%`). Remember that `%` can't use zero either.
- Keep a list of past results, and print it when the user types `history`.
- Replace the `if` chain with a dictionary of lambdas.

[All projects](../README.md) | [Next project →](02-temperature-converter.md)
