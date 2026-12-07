# Solutions: Stage 00

Try each exercise before you open its answer.

## Lesson 1

<details><summary>Show answers</summary>

1. It reads Python code and carries out the instructions.
2. It displays `120 + 135`. The quotation marks make it text, so Python does no arithmetic.
3. One version: (1) Write down the height of plant 1 and call it "tallest so far". (2) Look at the next plant. (3) If it is taller than "tallest so far", replace that number with its height. (4) Repeat steps 2 and 3 until no plants are left. (5) Report "tallest so far". You will write exactly this as a program in Stage 02.
4. People often leave out where to start, when to stop and what to do about ties.

</details>

## Lesson 2

<details><summary>Show answers</summary>

1. Google Colab.
2. (a) `.md`, (b) `.py`, (c) `.ipynb`.
3. No. VS Code is only the editor. Python is a separate program and is still installed.
4. VS Code, Jupyter Notebook and JupyterLab all point to Python on your computer. Anaconda delivers that Python. Colab points to a different Python, on Google's computers.

</details>

## Lesson 3

<details><summary>Show answers</summary>

1. `13`.
2. The `*` marks the environment that is active now.
3. Open Anaconda Prompt, then run `conda activate python-course`. For `venv`, go to your course folder and run `.venv\Scripts\activate`.
4. `conda create --name scratch python=3.13`, `conda activate scratch`, `python --version`, `conda deactivate`, then `conda env remove --name scratch`. You deactivate first because you can't remove the environment you are in.

</details>

## Lesson 4

<details><summary>Show answers</summary>

1. It moves up one folder.
2. `C:\Users\Ama\Documents`.
3. From your home folder: `cd Documents`, `mkdir python-course`, `cd python-course`, `mkdir practice`, `cd practice`.
4. `cd ..\..` on Windows, or `cd ../..` on macOS and Linux.

</details>

## Lesson 5

<details><summary>Show answers</summary>

1. Nothing. Python works out 10, but a script shows only what you print.
2. `>>>` means Python is waiting for Python code. `C:\Users\Ama>` means the terminal is waiting for a command.
3. Three `print` lines, for example:

```python
print("My name is Ama")
print("I study agricultural biotechnology")
print("I want to analyse plant images")
```

4. Multiply days by hours:

```python
print(365 * 24)
```

Output:

```text
8760
```

</details>

## Lesson 6

<details><summary>Show answers</summary>

1. **Python: Select Interpreter**.
2. On Google's computers.
3. Open the file and click ▷. If it fails, check the interpreter.
4. `NameError: name 'plants' is not defined`. Restarting cleared the memory.
5. Any three of: cells were run out of order, a package is missing, versions differ, or a data file exists only on the other computer.

</details>

## Lesson 7

<details><summary>Show answers</summary>

1. The last one.
2. (a) `NameError`, because capital letters matter. (b) `SyntaxError`.
3. Close the bracket on line 1, remove the space at the start of line 2, and change `pront` to `print`. Python reports grammar problems first, so you only see the `NameError` after fixing the other two.

```python
print("Start")
print("Middle")
print("End")
```

4. One example is `print(1 / 0)`, which gives a `ZeroDivisionError`, because dividing by zero has no answer.

</details>

## Lesson 8

<details><summary>Show answers</summary>

1. Yes. Git records versions on your own computer. GitHub is an optional place to store a copy.
2. Edit the file, add, commit, push.
3. Two.
4. GitHub's editor makes a commit for you when you save, so no terminal is needed.

</details>

## Assessment

<details><summary>Show answers</summary>

1. Python is the language and its interpreter. Anaconda is a bundle that includes Python, `conda` and many packages.
2. So that one project's packages can't break another's.
3. Whether the terminal is in the folder that contains `survey.py`.
4. When exploring data, or when code, results and notes belong together.
5. From the bottom up: the error type, then the line number.
6. It saves a snapshot of the files you added, with a message.

**Mini-project**

```python
print("MY PYTHON SETUP")
print("System: Windows 11")
print("Python: 3.13")
print("Minutes per week:", 5 * 45)
```

Output:

```text
MY PYTHON SETUP
System: Windows 11
Python: 3.13
Minutes per week: 225
```

The multiplication is outside the quotation marks, so Python calculates it.

</details>
