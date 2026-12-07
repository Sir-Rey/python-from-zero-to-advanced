# Lesson 4: while loops

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sir-Rey/python-from-zero-to-advanced/blob/main/notebooks/02-control-flow/04-while-loops.ipynb)

## Learning objectives

- Repeat code while a condition is true.
- Avoid and stop infinite loops.
- Choose between `for` and `while`.

## Introduction

Sometimes you don't know how many repeats you need. You water **until** the soil is wet, however long that takes.

## The idea in plain English

A `while` loop is an `if` that repeats. It checks the condition, runs the block, then goes back and checks again. It stops when the condition is false.

## Why it matters

Use `while` when the stopping point depends on what happens, such as a user giving a valid answer.

## Syntax

```text
while condition:
    do something
    change something that affects the condition
```

## Simple example

```python
moisture = 12

while moisture < 20:
    moisture += 3
    print(f"Watering... moisture is {moisture}")

print("Pump off")
```

Output:

```text
Watering... moisture is 15
Watering... moisture is 18
Watering... moisture is 21
Pump off
```

**Line by line:** 12 is below 20, so the block runs. Each pass adds 3. At 18 the condition is still true, so it runs once more. At 21 it is false, and Python moves on.

Notice that moisture ended at 21, not 20. The condition is checked only at the start of each pass.

## Asking until the answer is valid

Here the user typed `15`, then `6.5`:

<!-- stdin: 15|6.5 -->
```python
ph = float(input("Soil pH (0 to 14): "))
while ph < 0 or ph > 14:
    print("That is not a valid pH.")
    ph = float(input("Soil pH (0 to 14): "))
print(f"Recorded {ph}")
```

Output (including what the user typed):

```text
Soil pH (0 to 14): 15
That is not a valid pH.
Soil pH (0 to 14): 6.5
Recorded 6.5
```

## for or while?

| Situation | Use |
|---|---|
| You have a group of items, or know the number of repeats | `for` |
| You must repeat until something changes | `while` |

## Common mistakes

**The infinite loop.** Nothing here changes `day`, so it never ends:

```python exercise
day = 1
while day < 5:
    print(day)
```

**To stop it:** in Colab or a notebook, click the stop button (■) beside the cell. For a script in VS Code, click in the terminal panel and press `Ctrl+C`. Then add `day += 1` inside the loop.

Another trap is waiting for an exact decimal, such as `while x != 1.0`. Decimals are approximate, so the loop may step over the value. Use `<`.

> **Coming from R?** `while` works the same way in R, with braces instead of indentation.

## Practical applications

Repeated-growth questions, such as how long a population takes to pass a limit:

```python
aphids = 50
days = 0

while aphids < 1000:
    aphids *= 2
    days += 3

print(f"{aphids} aphids after {days} days")
```

Output:

```text
1600 aphids after 15 days
```

Here the population doubles every 3 days. `*=` means "multiply by and store".

## Exercises

**Level 1**

1. What does this print?

```python exercise
n = 10
while n > 0:
    n -= 4
print(n)
```

2. Which loop would you choose to (a) process 40 images, (b) keep asking for a password until it is right?

**Level 2**

3. Print a countdown from 5 to 1, then "Launch!".
4. You save 150 a month. How many months until you have at least 2,000?

## Challenge

5. Keep asking for plant heights until the user types `done`, then print how many were entered and their average. What should happen if the first entry is `done`?

## Summary

`while` repeats as long as its condition is true. Something inside the loop must eventually make it false. Know how to stop a runaway loop: ■ in a notebook, `Ctrl+C` for a script.

## Further reading

- [The Python Tutorial: First Steps Towards Programming](https://docs.python.org/3/tutorial/introduction.html#first-steps-towards-programming)

[← Previous](03-for-loops.md) | [Stage overview](../README.md) | [Next: break and continue →](05-break-and-continue.md)
