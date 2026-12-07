# Lesson 4: Running your first programs

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sir-Rey/python-from-zero-to-advanced/blob/main/notebooks/00-getting-started/04-running-python.ipynb)

## Learning objectives

- Run code in a notebook cell.
- Write, save and run a script in VS Code.
- Choose the right way for a task.

## Introduction

There are two main ways to run Python. In a **notebook**, you run small pieces and see each result straight away. A **script** is a saved `.py` file that runs from top to bottom.

## The idea in plain English

A notebook is like a lab notebook: try something, look at the result, make a note. A script is like a written protocol: finished, and repeatable tomorrow.

## Why it matters

Colab works with notebooks. VS Code works with both. Use notebooks to learn and explore, and scripts for programs you want to keep.

## In a notebook (Colab or VS Code)

Type this in a cell and press `Shift+Enter`:

```python
print("Plot survey started")
print("Plants counted:", 18 + 22)
```

Output:

```text
Plot survey started
Plants counted: 40
```

**Line by line:** the first line displays text. The second gives `print` two things separated by a comma. It shows both, with a space between them. Python works out `18 + 22` first.

## As a script in VS Code

1. Choose **File > New File**, then **Python File**.
2. Type the same two lines.
3. Press `Ctrl+S` and save it as `first_script.py`.
4. Click ▷ at the top right.

The result appears in a panel at the bottom called the **terminal**. VS Code types the command for you.

**Why it works:** Python reads the file from top to bottom and runs each line in turn.

## One difference to remember

A notebook shows the value of the **last line** of a cell by itself. A script shows only what you `print`. If you always use `print`, your code behaves the same in both.

## Common mistakes

- **Editing a script but not saving it.** Press `Ctrl+S` before you run it, so Python doesn't use the old version.
- **Skipping a cell.** In a notebook, run the cells from the top.
- **Naming a script after a Python module**, such as `random.py`. Python may then load your file by mistake.

## Practical applications

Explore this week's greenhouse readings in a notebook. Once the steps work, save them as a script and run it every Friday.

> **Coming from R?** A notebook is like an R Markdown document run one chunk at a time. Clicking ▷ in VS Code is like clicking **Source** in RStudio.

## Exercises

**Level 1**

1. A script contains only `5 + 5`. What does it display? What would a notebook cell show?
2. Which keys run a notebook cell?

**Level 2**

3. Print your name, your field of study and why you are learning Python, on three lines. If you use VS Code, save it as `about_me.py`.

## Challenge

4. Print the total number of hours in a year of 365 days. Let Python do the arithmetic.

## Summary

Use `Shift+Enter` for a cell and ▷ for a script. Notebooks are for exploring, and scripts are for keeping. Use `print` in both.

## Further reading

- [VS Code: Running Python code](https://code.visualstudio.com/docs/python/run)

[← Previous](03-setup-colab-and-vs-code.md) | [Stage overview](../README.md) | [Next: First errors →](05-first-errors.md)
