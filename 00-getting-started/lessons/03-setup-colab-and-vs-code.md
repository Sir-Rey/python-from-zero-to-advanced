# Lesson 3: Setting up Colab and VS Code

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sir-Rey/python-from-zero-to-advanced/blob/main/notebooks/00-getting-started/03-setup-colab-and-vs-code.ipynb)

## Learning objectives

- Open and run a course lesson in Google Colab.
- Set up VS Code to run Python.
- Choose between the two.

## Introduction

Everything in this course runs in **Google Colab** or **VS Code**. You need only one to begin. Colab is ready in two minutes, so start there if you are impatient.

| | Google Colab | VS Code |
|---|---|---|
| Install anything? | No | Yes, once |
| Needs internet? | Yes | Only for setup |
| Where code runs | Google's computers | Your computer |
| Best for | Working through the lessons | Writing programs you keep |

## The idea in plain English

Colab is a notebook on a website. VS Code is a workshop on your own computer. Both hand your code to Python, and the results are the same.

## Why it matters

A good workspace colours your code, points out mistakes and runs everything with one click.

## Option A: Google Colab

1. Open any lesson that has an **Open in Colab** button under its title, and click it.
2. Sign in with a Google account.
3. Choose **File > Save a copy in Drive**. Without this step, your changes are lost.
4. Click a grey code box, called a **cell**, and press `Shift+Enter` to run it.

The first time, Colab may warn that the notebook comes from GitHub. That is expected for this course.

Don't upload confidential research data to Colab without permission.

## Option B: VS Code

1. **Python.** If you already have Anaconda or Python 3.10 or later, skip this step. Otherwise install Python 3.13 from [python.org/downloads](https://www.python.org/downloads/).
2. **VS Code.** Install it from [code.visualstudio.com](https://code.visualstudio.com/).
3. **Extensions.** Press `Ctrl+Shift+X`, then install **Python** and **Jupyter**, both published by **Microsoft**.
4. **Course files.** On the course's GitHub page, click **Code > Download ZIP**. Right-click the downloaded file and choose **Extract All**.
5. **Open the folder.** In VS Code, choose **File > Open Folder** and select the extracted folder. If asked, say that you trust the authors.
6. **Choose Python.** Press `Ctrl+Shift+P`, type **Python: Select Interpreter**, and pick a Python from the list. If you have Anaconda, `base` is fine.

To run a **`.py` file**, open it and click ▷ at the top right. To run a **notebook**, open a file in the `notebooks` folder, click **Select Kernel**, choose the same Python, and press `Shift+Enter` in a cell. VS Code may offer to install a small package called `ipykernel`. Accept it.

> **Have an environment for real research?** Choose a different one here, so that your research setup stays unchanged.

> If you have exactly **Python 3.13.4**, install a newer 3.13 release. Python.org itself recommends this, because 3.13.4 introduced several bugs.

## The notebook trap: cells share a memory

This applies to notebooks in both Colab and VS Code. Cells run in the order **you run them**, not the order on the page. Suppose a notebook has these two cells:

```python
plants = 10
```

```python exercise
print(plants)
```

Run the first and then the second, and you see `10`. Restart the notebook and run only the second, and you get an error, because Python hasn't been told what `plants` is.

The Python process that remembers your values is called the **kernel** (Colab says "runtime" or "session"). If a notebook behaves strangely, restart it and run every cell from the top.

## Common mistakes

| What you see | Fix |
|---|---|
| Your Colab changes disappeared | Save a copy in Drive before you start |
| No ▷ button in VS Code | Check that the file name ends in `.py` and the Python extension is installed |
| VS Code says no interpreter is selected | Repeat step 6 |
| VS Code can't find the course files | Extract the ZIP first. Don't work inside it |

## Practical applications

Researchers often explore data in a notebook, then write the final program as a `.py` file in VS Code.

## Exercises

**Level 1**

1. Where does code in a Colab notebook run?
2. Which VS Code command chooses the Python to use?

**Level 2**

3. Open [Lesson 4](04-running-python.md) in Colab, save a copy in Drive and run the first cell.
4. Make a new notebook with the two cells above. Restart it and run only the second cell. What error do you get?

## Challenge

5. You receive a notebook that "works on my machine" but fails on yours. List three possible reasons.

## Summary

Colab needs only a browser. VS Code needs a one-time setup, and then runs both scripts and notebooks with one click.

## Further reading

- [Welcome to Colab](https://colab.research.google.com/)
- [VS Code: Getting started with Python](https://code.visualstudio.com/docs/python/python-tutorial)
- [VS Code: Jupyter notebooks](https://code.visualstudio.com/docs/datascience/jupyter-notebooks)

[← Previous](02-tools-untangled.md) | [Stage overview](../README.md) | [Next: Running your first programs →](04-running-python.md)
