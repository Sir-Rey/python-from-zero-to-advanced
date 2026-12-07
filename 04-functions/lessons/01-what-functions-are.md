# Lesson 1: What functions are

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sir-Rey/python-from-zero-to-advanced/blob/main/notebooks/04-functions/01-what-functions-are.ipynb)

## Learning objectives

- Explain what a function is and why programmers use them.
- Define a function and call it.

## Introduction

Suppose you need the same four lines in five places. If you copy them, you must fix every copy when something changes. A **function** lets you write them once, give them a name, and use the name.

## The idea in plain English

A function is like a lab protocol with a title. You write "DNA extraction" once. After that, people just say "do a DNA extraction".

There are two separate steps:

1. **Defining** the function: writing the protocol. Nothing happens yet.
2. **Calling** the function: carrying it out.

## Why it matters

- **Less repetition:** fix a mistake in one place.
- **Clearer code:** a good name explains what a block does.
- **Easier testing:** check one small piece at a time.

## Syntax

```text
def function_name():
    lines that belong to the function

function_name()
```

`def` is short for "define". The brackets and colon are required, and the lines inside are indented.

## Simple example

```python
def print_header():
    print("=" * 20)
    print("FIELD REPORT")
    print("=" * 20)


print("Starting")
print_header()
print("Plot 1 is healthy")
```

Output:

```text
Starting
====================
FIELD REPORT
====================
Plot 1 is healthy
```

**Line by line:** Python reads the `def` block and remembers it, without running it. That's why "Starting" comes first. `print_header()` then calls the function: Python jumps in, runs its three lines, and comes back to where it left off.

## Functions calling functions

```python
def water():
    print("Pump on")


def morning_routine():
    print("Good morning")
    water()


morning_routine()
```

Output:

```text
Good morning
Pump on
```

Big tasks are built from small functions, just as a long protocol refers to shorter ones.

> **Coming from R?** `f <- function() { }` becomes `def f():`.

## Common mistakes

- **Forgetting the brackets.** `print_header` alone refers to the function without running it. Nothing is printed and there is no error.
- **Calling a function before defining it.** In a script, the `def` must come first. In a notebook, run its cell first.
- **Changing a function in a notebook but not running its cell again.** Python still uses the old version.

**Naming:** use `snake_case` and start with a verb: `print_report`, `count_bases`.

## Practical applications

Printing a standard report header, or running the same cleaning steps on every dataset.

## Exercises

**Level 1**

1. What does this print?

```python exercise
def greet():
    print("Hello")


print("A")
greet()
greet()
```

2. What is the difference between defining and calling a function?

**Level 2**

3. Write a function `print_line()` that prints 30 dashes. Use it above and below the text "Results".

## Challenge

4. Write three functions, `prepare()`, `plant()` and `harvest()`, that each print one line. Write a fourth, `run_season()`, that calls them in order. Call it twice.

## Summary

`def` creates a function, and its name with brackets calls it. Functions let you write something once and use it many times.

## Further reading

- [The Python Tutorial: Defining Functions](https://docs.python.org/3/tutorial/controlflow.html#defining-functions)

[Stage overview](../README.md) | [Next: Parameters and return →](02-parameters-and-return.md)
