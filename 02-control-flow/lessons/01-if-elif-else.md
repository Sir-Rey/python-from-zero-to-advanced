# Lesson 1: if, elif and else

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sir-Rey/python-from-zero-to-advanced/blob/main/notebooks/02-control-flow/01-if-elif-else.ipynb)

## Learning objectives

- Run code only when a condition is true.
- Choose between several options.
- Put conditions in the right order.

## Introduction

"If the soil is dry, water the plants. Otherwise, wait." You make decisions like this all day. The `if` statement gives the same ability to a program.

## The idea in plain English

Picture a fork in a path with a sign asking a yes-or-no question. The answer, `True` or `False`, decides which way you go.

## Why it matters

Without decisions, a program treats every situation the same: the same advice for wet and dry soil.

## Syntax

```text
if condition:
    runs when the condition is true
elif another_condition:
    runs when the first was false and this one is true
else:
    runs when none of the above was true
```

Each condition line ends with a colon. The lines that belong to it are indented by 4 spaces and are called a **block**. `elif` is short for "else if". You can have several `elif` parts or none, and `else` is optional.

## Simple examples

```python
soil_moisture = 15

if soil_moisture < 20:
    print("Soil is dry")
    print("Start irrigation")
else:
    print("No water needed")

print("Check complete")
```

Output:

```text
Soil is dry
Start irrigation
Check complete
```

**Line by line:** `15 < 20` is true, so both lines in the first block run and the `else` block is skipped. The last line isn't indented, so it always runs.

### Several options

```python
ph = 5.2

if ph < 5.5:
    print("Strongly acidic")
elif ph < 7:
    print("Slightly acidic")
elif ph == 7:
    print("Neutral")
else:
    print("Alkaline")
```

Output:

```text
Strongly acidic
```

Python checks from the top and runs only the **first** match. 5.2 is also less than 7, but Python never gets that far.

> **Coming from R?** Same idea with different punctuation: no brackets needed around the condition, a colon instead of `{`, and `elif` instead of `else if`.

## Common mistakes

**Wrong order.** This runs but gives a wrong answer:

```python
score = 85

if score >= 50:
    print("Pass")
elif score >= 80:
    print("Distinction")
```

Output:

```text
Pass
```

85 already matched the first condition. Put the strictest condition first.

**A missing colon:**

```python error
if 5 > 3
    print("Yes")
```

Output:

```text
SyntaxError: expected ':'
```

## Practical applications

Guarding against impossible values. Here the user entered 0 seeds:

```python
planted = 0
germinated = 0

if planted == 0:
    print("No seeds planted, so no percentage.")
else:
    print(f"Germination: {germinated / planted:.1%}")
```

Output:

```text
No seeds planted, so no percentage.
```

## Exercises

**Level 1**

1. What does this print when `temp = 30`?

```python exercise
if temp > 35:
    print("Heat stress")
elif temp > 25:
    print("Warm")
else:
    print("Cool")
```

2. In an `if`/`elif`/`else` chain, how many blocks can run?

**Level 2**

3. Ask for a whole number and print whether it is positive, negative or zero.
4. Ask for a score and print a grade: A for 80 or more, B for 70 or more, C for 60 or more, otherwise F.

## Challenge

5. Improve exercise 4 so that a score below 0 or above 100 prints "Invalid score". Where in the chain must that check go?

## Summary

`if` checks a condition, `elif` offers another and `else` catches the rest. Only the first match runs, so order matters.

## Further reading

- [The Python Tutorial: if Statements](https://docs.python.org/3/tutorial/controlflow.html#if-statements)

[Stage overview](../README.md) | [Next: Nested conditions →](02-nested-conditions.md)
