# Lesson 5: Running Python: interactive and scripts

## Learning objectives

- Run Python interactively.
- Write, save and run a script.
- Choose the right way for a task.

## Introduction

There are two main ways to run Python. You can have a conversation with it, one line at a time, or hand it a finished file to run from top to bottom.

## The idea in plain English

**Interactive mode** is like a calculator: type, press Enter, see the answer. Nothing is saved. A **script** is a saved `.py` file, like a written protocol you can repeat tomorrow.

## Why it matters

Use interactive mode to try out one line. Use a script for anything you will want again.

## Interactive mode

With your environment active, type `python` and press Enter. You will see `>>>`, which is Python's own prompt.

```pycon
>>> 12 * 4
48
>>> print("Ready")
Ready
>>> exit()
```

**Line by line:** Python works out `12 * 4` and shows the result straight away. `print` displays text. `exit()` leaves Python and returns you to the terminal.

## Your first script

1. Open VS Code, or Notepad for now.
2. Type this:

```python
print("Plot survey started")
print("Plants counted:", 18 + 22)
```

3. Save it as `first_script.py` in your course folder. In Notepad, set "Save as type" to **All files**, or you'll get `first_script.py.txt`.
4. In the terminal, go to that folder and run `python first_script.py`.

Output:

```text
Plot survey started
Plants counted: 40
```

**Line by line:** the first line displays text. The second gives `print` two things separated by a comma. It shows both, with a space between them. Python works out `18 + 22` first.

**Why it works:** Python reads a script from top to bottom and runs each line in turn.

One difference to remember: interactive mode shows results by itself, but a script shows only what you `print`.

## Common mistakes

- **`can't open file`**: the terminal is in the wrong folder. Use `dir` to check that the file is there.
- **Typing `python first_script.py` after `>>>`**: that is a terminal command, not Python code. Type `exit()` first.
- **Editing but not saving.** Python runs the saved version. Press `Ctrl+S`.
- **Naming a script after a Python module**, such as `random.py`. Python may then load your file by mistake.

## Practical applications

A script that summarises the week's greenhouse readings can be run every Friday with one command.

> **Coming from R?** `python script.py` works like `Rscript script.R`. In both, top-level results in interactive mode appear automatically, but Python scripts need `print`.

## Exercises

**Level 1**

1. A script contains only `5 + 5`. What does it display?
2. What is the difference between `>>>` and `C:\Users\Ama>`?

**Level 2**

3. Write a script `about_me.py` that prints your name, your field of study and why you are learning Python, on three lines.

## Challenge

4. Write a script that prints the total number of hours in a year of 365 days. Let Python do the arithmetic.

## Summary

Interactive mode is for trying things. Scripts are for keeping things. Scripts show only what you print.

## Further reading

- [The Python Tutorial: Using the Python Interpreter](https://docs.python.org/3/tutorial/interpreter.html)

[← Previous](04-the-terminal.md) | [Stage overview](../README.md) | [Next: Editors and notebooks →](06-editors-and-notebooks.md)
