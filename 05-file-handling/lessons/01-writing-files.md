# Lesson 1: Writing text files

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sir-Rey/python-from-zero-to-advanced/blob/main/notebooks/05-file-handling/01-writing-files.ipynb)

## Learning objectives

- Create a text file from Python.
- Choose between replacing and adding.
- Explain what `with` does.

## Introduction

A variable lives in the computer's memory, and is gone when the program ends. A **file** stays on disk until you delete it.

## The idea in plain English

Using a file is like using a field notebook: **open** it, **write** in it, **close** it. If you forget to close it, some of your notes may never be saved. Python's `with` closes it for you, even if something goes wrong.

## Why it matters

Saved results can be checked, shared and used by other programs.

## Syntax

```text
with open("file_name.txt", "mode", encoding="utf-8") as file:
    use file here
```

| Mode | Meaning | If the file already exists |
|---|---|---|
| `"w"` | Write | **Everything in it is erased** |
| `"a"` | Append (add to the end) | Kept, and new text is added |
| `"x"` | Create | Stops with an error |
| `"r"` | Read (the default) | Opened for reading |

`encoding="utf-8"` says how letters are stored. Include it every time, and letters such as é or ɔ will work on every computer.

## Simple examples

### Write, then check

```python
with open("notes.txt", "w", encoding="utf-8") as file:
    file.write("Plot 1 is healthy\n")
    file.write("Plot 2 has rust\n")

with open("notes.txt", encoding="utf-8") as file:
    print(file.read())
```

Output:

```text
Plot 1 is healthy
Plot 2 has rust
```

**Line by line:** `open` creates the file, and `as file` gives it a name. `.write` adds text. Unlike `print`, it does not start a new line by itself, so we add `\n`. When the indented block ends, the file closes. The second part opens it again and reads everything.

### Add to the end

```python continue
with open("notes.txt", "a", encoding="utf-8") as file:
    file.write("Plot 3 was replanted\n")

with open("notes.txt", encoding="utf-8") as file:
    print(file.read())
```

Output:

```text
Plot 1 is healthy
Plot 2 has rust
Plot 3 was replanted
```

### Replace everything

```python continue
with open("notes.txt", "w", encoding="utf-8") as file:
    file.write("Only this line is left\n")

with open("notes.txt", encoding="utf-8") as file:
    print(file.read())
```

Output:

```text
Only this line is left
```

The three earlier notes are gone. Mode `"w"` gives no warning.

## More examples

### Write a list, one item per line

```python
varieties = ["A", "B", "C"]
with open("varieties.txt", "w", encoding="utf-8") as file:
    for variety in varieties:
        file.write(f"{variety}\n")

with open("varieties.txt", encoding="utf-8") as file:
    print(file.read())
```

Output:

```text
A
B
C
```

### Join a list into one string

```python
bases = ["A", "T", "G"]
print("".join(bases))
print(", ".join(bases))
print("\n".join(bases))
```

Output:

```text
ATG
A, T, G
A
T
G
```

`separator.join(list)` glues strings together with the separator between them.

### Use print to write

```python
with open("report.txt", "w", encoding="utf-8") as file:
    print("Mean yield:", 4.2, file=file)
    print("Plots:", 24, file=file)

with open("report.txt", encoding="utf-8") as file:
    print(file.read())
```

Output:

```text
Mean yield: 4.2
Plots: 24
```

With `file=file`, `print` writes to the file and not the screen. It converts numbers and adds new lines for you.

### A reusable function

```python
def save_lines(file_name, lines):
    """Write each item on its own line."""
    with open(file_name, "w", encoding="utf-8") as file:
        for line in lines:
            file.write(f"{line}\n")


save_lines("heights.txt", [142, 165, 158])
with open("heights.txt", encoding="utf-8") as file:
    print(file.read())
```

Output:

```text
142
165
158
```

### Protect an existing file

```python error
with open("results.txt", "w", encoding="utf-8") as file:
    file.write("Important results\n")

with open("results.txt", "x", encoding="utf-8") as file:
    file.write("New results\n")
```

Output:

```text
FileExistsError: [Errno 17] File exists: 'results.txt'
```

Mode `"x"` refuses to touch a file that exists, so your important results are safe.

> **Coming from R?** `writeLines(x, "file.txt")` does the same as `save_lines`.

## Common mistakes

**Writing a number directly:**

```python error
with open("count.txt", "w", encoding="utf-8") as file:
    file.write(42)
```

Output:

```text
TypeError: write() argument must be str, not int
```

Use `file.write(str(42))` or an f-string.

**Where did my file go?** In a notebook, it is usually saved next to the notebook. For a VS Code script, it goes in the folder you opened in VS Code. In Colab, click the folder icon on the left, and **download the file** before your session ends.

## Practical applications

Daily logs, reports, and lists of samples that need to be measured again.

## Exercises

**Level 1**

1. Which mode adds to a file without erasing it?
2. What is in the file after `file.write("A")` and then `file.write("B")`?

**Level 2**

3. Write the numbers 1 to 5 and their squares to `squares.txt`, one pair per line, such as `2 4`.
4. Write `log(message)`, which adds one line to `log.txt` each time you call it. Call it three times.

## Challenge

5. Write `save_report(file_name, yields)`. It takes a dictionary of variety yields and writes a title, one aligned line for each variety, and the mean.

## Summary

Use `with open(...)` so files always close. `"w"` replaces and `"a"` adds. Always give the encoding.

## Further reading

- [The Python Tutorial: Reading and Writing Files](https://docs.python.org/3/tutorial/inputoutput.html#reading-and-writing-files)

[Stage overview](../README.md) | [Next: Reading text files →](02-reading-files.md)
