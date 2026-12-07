# Lesson 2: The tools, untangled

## Learning objectives

- Say what Python, Anaconda, Jupyter Notebook, JupyterLab, Google Colab and VS Code each do.
- Choose between `.py`, `.ipynb` and `.md` files.

## Introduction

Beginners often ask "should I use Python or Anaconda?" or "Jupyter or Python?". These are not alternatives. They do different jobs and work together.

## The idea in plain English

Think of a kitchen. Python is the cook, who does the work. Anaconda is a delivery that brings the cook along with a stocked pantry. VS Code and Jupyter are two styles of counter where you write down what you want. Colab is a rented kitchen you reach over the internet.

| Tool | What it is | Does it run your code? |
|---|---|---|
| **Python** | The language and its interpreter | Yes, always. Everything below relies on it |
| **Anaconda** | A bundle: Python, the `conda` manager and many scientific packages | Through the Python inside it |
| **Jupyter Notebook** | A page in your browser that mixes code, results and notes | It passes code to Python on your computer |
| **JupyterLab** | The larger workspace for the same notebooks, with tabs and a file browser | Same as above |
| **Google Colab** | Notebooks hosted by Google, with nothing to install | On Google's computers, not yours |
| **VS Code** | A text editor for code, with add-ons | It passes code to the Python you select |

## Why it matters

When something breaks, you need to know which tool to look at. "Package not found" is usually about which *Python* is being used, not about VS Code or Jupyter.

## File types

| Ending | What it is | Use it for |
|---|---|---|
| `.py` | Plain text containing Python code | Programs you run again, and code you reuse |
| `.ipynb` | A Jupyter notebook: code, output and notes together | Exploring data and showing results |
| `.md` | Markdown: plain text with simple formatting marks | Documentation, such as this lesson |

## Simple example

Here is some Markdown:

```markdown
# My field notes
Plot 4 was **replanted** in June.
```

GitHub shows the first line as a large heading and the word "replanted" in bold.

**Line by line:** `#` at the start of a line makes a heading. Two asterisks on each side make text bold.

> **Coming from R?** R is to Python as RStudio is to VS Code. An R Markdown file (`.Rmd`) plays a similar role to a notebook.

## Common mistakes

- **Installing Python several times** and losing track of which one is running. Lesson 3 shows how to choose one in VS Code.
- **Saving important files only inside a Colab session.** Colab's temporary storage is wiped. Save to Google Drive or download the file.
- **Opening `.py` files in Word.** Word adds hidden formatting. Use a code editor.

## Practical applications

A common research pattern is to explore the data in a notebook, then move the steps that worked into a `.py` script that can be rerun next season.

## Exercises

**Level 1**

1. Which of the six tools can you use without installing anything?
2. Which file type suits (a) instructions for a colleague, (b) a program that runs every week, (c) a first look at new data?

**Level 2**

3. A friend says, "I deleted VS Code, so now I have no Python." Is that right? Explain.

## Challenge

4. Draw a diagram connecting all six tools. Put Python in the centre.

## Summary

Python runs the code. Anaconda delivers Python and packages. VS Code and Jupyter are places to write code, and Colab is Jupyter-style notebooks on Google's computers. **In this course you will use Colab or VS Code.**

## Further reading

- [Project Jupyter documentation](https://docs.jupyter.org/)
- [GitHub: Basic writing and formatting syntax](https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax)

[← Previous](01-what-is-programming.md) | [Stage overview](../README.md) | [Next: Setting up Colab and VS Code →](03-setup-colab-and-vs-code.md)
