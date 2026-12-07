# Lesson 5: Reading your first error messages

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sir-Rey/python-from-zero-to-advanced/blob/main/notebooks/00-getting-started/05-first-errors.ipynb)

## Learning objectives

- Find the useful parts of an error message.
- Recognise three errors every beginner meets.
- Follow a calm routine for fixing them.

## Introduction

You will see errors every day, and so does every professional. An error message is Python telling you what it couldn't do and where.

## The idea in plain English

Python's error report is called a **traceback**. Read it **from the bottom up**:

1. The **last line** gives the type of error and a description.
2. The lines above give the file and **line number**.

## Why it matters

People who read the last line often fix a problem in seconds. People who skip it change things at random.

The examples below show a script called `count.py`. In Colab and other notebooks the layout, and sometimes the wording, is a little different. You read it the same way.

## Example 1: a name Python doesn't know

```python error
print("Counting plants")
prnt("Done")
```

Output:

```text
Counting plants
Traceback (most recent call last):
  File "count.py", line 2, in <module>
    prnt("Done")
    ^^^^
NameError: name 'prnt' is not defined. Did you mean: 'print'?
```

**Reading it:** the last line says Python doesn't know the name `prnt`, and even suggests the fix. Above it, `line 2` says where. "Counting plants" appeared because line 1 ran before the problem.

## Example 2: code Python can't read

```python error
print("Counting plants"
```

Output:

```text
  File "count.py", line 1
    print("Counting plants"
         ^
SyntaxError: '(' was never closed
```

**Reading it:** a `SyntaxError` breaks Python's grammar rules. Python checks the whole file before starting, so **nothing** runs.

## Example 3: space in the wrong place

```python error
print("Plot 1")
  print("Plot 2")
```

Output:

```text
  File "count.py", line 2
    print("Plot 2")
IndentationError: unexpected indent
```

**Reading it:** spaces at the start of a line have meaning in Python. Line 2 starts with spaces for no reason Python can see.

## A routine for fixing errors

1. Read the last line.
2. Go to the line number. If it looks fine, check the line **above** it.
3. Change **one** thing.
4. Run it again (in VS Code, save first).
5. Still stuck? Search for the last line, leaving out your own file names.

## Common mistakes

- Looking only at the top of a long message.
- Changing several things at once, so you never learn which one worked.
- Forgetting to save before running again.

## Practical applications

When you ask for help, include the code, the full traceback and what you expected to happen. You'll get much better answers.

## Exercises

**Level 1**

1. Which line of a traceback should you read first?
2. Name the error type each line would cause: (a) `Print("hi")`, (b) `print("hi"`.

**Level 2**

3. This script has three mistakes. Type it in, then fix them one at a time, using the messages.

```python exercise
print("Start"
 print("Middle")
pront("End")
```

## Challenge

4. Cause an error that isn't in this lesson. Write down its type and explain it in your own words.

## Summary

Read from the bottom up: what went wrong, then where. Change one thing at a time.

## Further reading

- [The Python Tutorial: Errors and Exceptions](https://docs.python.org/3/tutorial/errors.html) (the first two sections are enough for now)

[← Previous](04-running-python.md) | [Stage overview](../README.md) | [Next: Git and GitHub →](06-git-and-github.md)
