# Lesson 2: Reading text files

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sir-Rey/python-from-zero-to-advanced/blob/main/notebooks/05-file-handling/02-reading-files.ipynb)

## Learning objectives

- Read a whole file, or one line at a time.
- Turn lines of text into numbers and records.
- Skip blank lines and comments.

## Introduction

Instruments, sensors and colleagues give you text files. Reading one is easy. The real skill is turning its text into useful data, which is called **parsing**.

## The idea in plain English

You can photocopy a whole page at once, or read it line by line with a finger. Line by line is usually better, and it works even for enormous files.

## Why it matters

Much scientific data is plain text underneath: CSV tables, DNA sequences and sensor logs.

## Simple examples

First, a small file to practise on:

```python
with open("heights.txt", "w", encoding="utf-8") as file:
    file.write("142\n165\n158\n")
```

### The whole file at once

```python continue
with open("heights.txt", encoding="utf-8") as file:
    text = file.read()
print(text)
print(repr(text))
```

Output:

```text
142
165
158

'142\n165\n158\n'
```

`repr` shows the string as Python stores it, including the hidden `\n` characters.

### One line at a time

```python continue
with open("heights.txt", encoding="utf-8") as file:
    for line in file:
        print(line)
```

Output:

```text
142

165

158
```

Why the blank lines? Each line already ends with `\n`, and `print` adds another. Use `.strip()`:

```python continue
with open("heights.txt", encoding="utf-8") as file:
    for line in file:
        print(line.strip())
```

Output:

```text
142
165
158
```

### Turn lines into numbers

```python continue
with open("heights.txt", encoding="utf-8") as file:
    heights_cm = [float(line) for line in file]
print(heights_cm)
print(sum(heights_cm) / len(heights_cm))
```

Output:

```text
[142.0, 165.0, 158.0]
155.0
```

Everything in a text file is text, just like `input()`. `float` ignores the `\n` at the end.

### A list of lines

```python continue
with open("heights.txt", encoding="utf-8") as file:
    lines = file.read().splitlines()
print(lines)
```

Output:

```text
['142', '165', '158']
```

`.splitlines()` cuts the text into lines and removes the `\n` characters.

## More examples

### Split a line into parts

```python
line = "S1 North 6.4"
parts = line.split()
print(parts)

name, site, ph = parts
print(name, float(ph) + 1)
print("A,B,C".split(","))
```

Output:

```text
['S1', 'North', '6.4']
S1 7.4
['A', 'B', 'C']
```

`.split()` cuts at spaces. Give it another separator, such as a comma, and it cuts there.

### Skip blank lines and comments

```python
with open("sensor.txt", "w", encoding="utf-8") as file:
    file.write("# Greenhouse 2\n08:00 21.5\n\n12:00 29.0\n16:00 27.5\n")

readings = []
with open("sensor.txt", encoding="utf-8") as file:
    for line in file:
        line = line.strip()
        if line == "" or line.startswith("#"):
            continue
        time, temperature = line.split()
        readings.append((time, float(temperature)))

print(readings)
print(max(readings, key=lambda reading: reading[1]))
```

Output:

```text
[('08:00', 21.5), ('12:00', 29.0), ('16:00', 27.5)]
('12:00', 29.0)
```

**How it works:** clean the line, skip it if it's empty or a comment, split it, convert the number and store the record. This pattern reads most simple files.

### Count words

```python
with open("notes.txt", "w", encoding="utf-8") as file:
    file.write("rust in plot 1\nno rust in plot 2\nrust in plot 3\n")

counts = {}
with open("notes.txt", encoding="utf-8") as file:
    for line in file:
        for word in line.split():
            counts[word] = counts.get(word, 0) + 1
print(counts["rust"], counts["no"])
```

Output:

```text
3 1
```

### Find matching lines

```python continue
with open("notes.txt", encoding="utf-8") as file:
    for number, line in enumerate(file, start=1):
        if "no rust" in line:
            print(f"Line {number}: {line.strip()}")
```

Output:

```text
Line 2: no rust in plot 2
```

### Read from one file, write to another

```python continue
with open("notes.txt", encoding="utf-8") as source:
    with open("loud_notes.txt", "w", encoding="utf-8") as target:
        for line in source:
            target.write(line.upper())

with open("loud_notes.txt", encoding="utf-8") as file:
    print(file.read())
```

Output:

```text
RUST IN PLOT 1
NO RUST IN PLOT 2
RUST IN PLOT 3
```

### Read DNA sequences in FASTA format

FASTA is a common format in biology. A line starting with `>` names a sequence, and the lines below hold its bases.

```python
with open("genes.fasta", "w", encoding="utf-8") as file:
    file.write(">gene1\nATGC\nGGTA\n>gene2\nTTAA\n")

sequences = {}
name = None
with open("genes.fasta", encoding="utf-8") as file:
    for line in file:
        line = line.strip()
        if line.startswith(">"):
            name = line[1:]
            sequences[name] = ""
        else:
            sequences[name] += line
print(sequences)
```

Output:

```text
{'gene1': 'ATGCGGTA', 'gene2': 'TTAA'}
```

`line[1:]` drops the `>`. Each following line is added to the current sequence.

> **Coming from R?** `readLines("file.txt")` is like `file.read().splitlines()`, and `strsplit(x, ",")` is like `x.split(",")`.

## Common mistakes

**The file isn't there:**

```python error
with open("missing.txt", encoding="utf-8") as file:
    print(file.read())
```

Output:

```text
FileNotFoundError: [Errno 2] No such file or directory: 'missing.txt'
```

Check the spelling, the file ending and the folder.

**Reading twice.** After `.read()` you are at the end of the file, so a second `.read()` gives an empty string:

```python
with open("short.txt", "w", encoding="utf-8") as file:
    file.write("Hello")

with open("short.txt", encoding="utf-8") as file:
    print(repr(file.read()))
    print(repr(file.read()))
```

Output:

```text
'Hello'
''
```

## Practical applications

Reading sensor logs, DNA sequences and exports from lab instruments.

## Exercises

**Level 1**

1. What type is each `line` in `for line in file`?
2. What does `"a;b;c".split(";")` give?

**Level 2**

3. Write the lines `A 4.2`, `B 3.6` and `C 5.0` to a file. Read it back into a dictionary of yields.
4. Count the lines in that file without storing them in a list.

## Challenge

5. Using the FASTA example, write `read_fasta(file_name)`. Print the name, length and GC percentage of each sequence.

## Summary

Loop through a file line by line. Strip, skip, split, convert, store.

## Further reading

- [The Python Tutorial: Methods of File Objects](https://docs.python.org/3/tutorial/inputoutput.html#methods-of-file-objects)

[← Previous](01-writing-files.md) | [Stage overview](../README.md) | [Next: Paths and folders →](03-paths-and-folders.md)
