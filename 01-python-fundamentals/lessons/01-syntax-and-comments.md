# Lesson 1: Syntax, indentation and comments

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sir-Rey/python-from-zero-to-advanced/blob/main/notebooks/01-python-fundamentals/01-syntax-and-comments.ipynb)

## Learning objectives

- Explain what syntax means.
- Know when spaces matter.
- Write comments that help.

## Introduction

**Syntax** means the grammar rules of a language. People understand a sentence with a missing comma. Python stops and reports an error.

## The idea in plain English

Three rules cover most of it for now:

1. Write one instruction per line.
2. Capital and small letters are different: `print` works, `Print` doesn't.
3. Spaces at the **start** of a line have meaning. This is **indentation**.

A **comment** is a note for people. Python ignores everything from `#` to the end of the line.

## Why it matters

You will read your code far more often than you write it. Six months from now, you are effectively a stranger to it.

## Syntax and a simple example

```python
# Seed needed for one plot
print(25 * 4)  # 25 seeds per row, 4 rows
```

Output:

```text
100
```

**Line by line**

1. The whole line is a comment, so Python skips it.
2. Python calculates `25 * 4` (`*` means multiply) and prints the result. The comment after it is ignored.

## A first look at indentation

You will learn `if` in Stage 02. For now, just notice the spaces:

```python
if 30 > 20:
    print("It is hot")
print("Finished")
```

Output:

```text
It is hot
Finished
```

The four spaces say "this line belongs to the `if` above". The last line has no spaces, so it stands alone.

> **Coming from R?** R groups lines with curly braces `{ }`, and its indentation is only decoration. In Python, the indentation **is** the grouping. Comments use `#` in both.

## Common mistakes

| Mistake | Problem | Better |
|---|---|---|
| `Print("hi")` | Capital P | `print("hi")` |
| Mixing tabs and spaces | Python may refuse to run the file | Always use 4 spaces (VS Code does this when you press Tab) |
| `print(5)  # prints 5` | The comment repeats the code | Explain **why**, not what |

## Practical applications

Comments are the place for units, sources and reasons: `# Plot 7 left out: flooded on 3 June`.

## Exercises

**Level 1**

1. What does this print?

```python exercise
# print("A")
print("B")  # print("C")
```

2. Fix this line: `Print("Harvest complete")`

**Level 2**

3. Write a three-line script that prints the number of seconds in a day. Use a comment to explain the calculation.

## Challenge

4. Programmers "comment out" lines to switch them off for a while. When is that useful, and why shouldn't you leave such lines in finished work?

## Summary

Python cares about capital letters and the spaces that start a line. Use comments to explain why.

## Further reading

- [PEP 8, Python's style guide: Comments](https://peps.python.org/pep-0008/#comments)

[Stage overview](../README.md) | [Next: Variables →](02-variables.md)
