# Lesson 6: Setting up VS Code, Jupyter and Colab

## Learning objectives

- Run a script in VS Code using your course environment.
- Create and run a notebook.
- Avoid the most common notebook trap.

## Introduction

You can write Python in Notepad, but a proper editor colours your code, spots mistakes and runs the file for you. Stages 00 to 10 use scripts, so **VS Code is the one to set up now**. Notebooks become important in Stage 11.

## VS Code

1. Install it from [code.visualstudio.com](https://code.visualstudio.com/).
2. Open the Extensions panel (`Ctrl+Shift+X`), search for **Python** and install the one published by **Microsoft**.
3. Choose **File > Open Folder** and open your course folder.
4. Press `Ctrl+Shift+P`, type **Python: Select Interpreter**, and choose `python-course` (or `.venv`).
5. Open `first_script.py` and click the run button (▷) at the top right.

Step 4 matters most. It tells VS Code *which* Python to use.

## Jupyter

With your environment active, install JupyterLab once, then start it:

```console
conda install jupyterlab
jupyter lab
```

If you chose Option B in Lesson 3, use `pip install jupyterlab` for the first line. JupyterLab opens in your browser, but it is running on your own computer. Create a Python notebook, type code into a **cell**, and press `Shift+Enter` to run it.

## Google Colab

Go to [colab.research.google.com](https://colab.research.google.com/), sign in with a Google account and create a notebook. Your code runs on Google's computers, so don't upload confidential data without permission.

## The idea in plain English: cells share a memory

Cells run in the order **you run them**, not the order on the page. Suppose a notebook has these two cells:

```python
plants = 10
```

```python exercise
print(plants)
```

Run the first and then the second, and you see `10`. Restart the notebook and run only the second, and you get an error, because Python hasn't been told what `plants` is.

## Why it matters

A notebook can look correct while depending on a cell you deleted an hour ago. Before you trust or share one, choose **Restart Kernel and Run All Cells**. The **kernel** is the Python process working behind the notebook.

## Common mistakes

- **Wrong interpreter in VS Code**, so installed packages seem to be missing. Repeat step 4.
- **Closing the terminal that runs Jupyter.** That stops Jupyter.
- **Running cells out of order.**

## Practical applications

Use VS Code for a script that processes every image in a folder, and a notebook to look at a few results and make notes.

## Exercises

**Level 1**

1. Which VS Code command chooses the Python to use?
2. Where does code in a Colab notebook run?

**Level 2**

3. Run `about_me.py` from Lesson 5 using the run button in VS Code.
4. Make a notebook with the two cells above. Restart the kernel and run only the second cell. What error do you get?

## Challenge

5. You receive a notebook that "works on my machine" but fails on yours. List three possible reasons.

## Summary

Select the right interpreter in VS Code. In notebooks, restart and run everything before trusting the result.

## Further reading

- [VS Code: Getting started with Python](https://code.visualstudio.com/docs/python/python-tutorial)
- [JupyterLab documentation](https://jupyterlab.readthedocs.io/)

[← Previous](05-running-python.md) | [Stage overview](../README.md) | [Next: First errors →](07-first-errors.md)
