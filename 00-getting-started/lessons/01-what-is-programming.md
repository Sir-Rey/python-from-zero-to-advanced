# Lesson 1: What programming and Python are

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sir-Rey/python-from-zero-to-advanced/blob/main/notebooks/00-getting-started/01-what-is-programming.ipynb)

## Learning objectives

- Explain what a program is.
- Explain what Python and the Python interpreter are.
- Name things Python is good at, and things it is not.

## Introduction

A **program** is a list of instructions that a computer follows, in order. A lab protocol is a close comparison: take the sample, weigh it, record the weight, repeat for the next sample. **Programming** is writing such instructions in a language the computer can process.

The difference is that a person fills gaps in a protocol using common sense. A computer does not. It does exactly what you wrote, including your mistakes.

## The idea in plain English

**Python** is a programming language: a set of words and rules for writing instructions. The **Python interpreter** is the program that reads those instructions and carries them out. When people say "install Python", they mean the interpreter and the tools that come with it.

```text
your code  →  Python interpreter  →  result
```

## Why it matters

Suppose you measured the height of 2,000 plants. Averaging them by hand is slow, and nobody can check how you did it. A short program does it in under a second, does it the same way every time, and leaves a record of the method.

## A first look

Just read this for now. Lesson 3 shows you how to run code.

```python
print("Hello, field!")
print(120 + 135)
```

Output:

```text
Hello, field!
255
```

**Line by line**

1. `print(...)` tells Python to display something. The quotation marks say "this is text, show it as it is".
2. There are no quotation marks here, so Python treats `120 + 135` as arithmetic and displays the answer.

## Strengths and limitations

| Python is good at | Python is weaker at |
|---|---|
| Data analysis, statistics and plotting | Raw speed in long calculations (libraries written in faster languages help) |
| Machine learning and image analysis | Phone apps |
| Automating repetitive computer tasks | Software for very small devices |
| Being readable | Catching type mistakes before the program runs |

> **Coming from R?** R was designed for statistics. Python is a general-purpose language that gained excellent data tools later. Both are good choices for research. Many people use both.

## Common mistakes

- **Expecting the computer to guess.** A missing quotation mark matters.
- **Trying to memorise everything.** Working programmers look things up daily. Aim to understand, then look up the details.

## Practical applications

Measuring leaf area from photos, cleaning a messy field-trial spreadsheet, counting the bases in a DNA sequence, and renaming 500 image files.

## Exercises

**Level 1**

1. In one sentence, what does the Python interpreter do?
2. Predict what `print("120 + 135")` displays. Look closely at the quotation marks.

**Level 2**

3. Write, in plain English, numbered instructions for finding the tallest of ten plants. Assume the reader has no common sense at all.

## Challenge

4. Give your instructions from exercise 3 to someone and ask them to follow them literally. What did you leave out?

## Summary

A program is a list of exact instructions. Python is the language, and the interpreter carries the instructions out.

## Further reading

- [The Python Tutorial: Whetting Your Appetite](https://docs.python.org/3/tutorial/appetite.html)

[Stage overview](../README.md) | [Next: The tools, untangled →](02-tools-untangled.md)
