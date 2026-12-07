# Lesson 4: Strings

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sir-Rey/python-from-zero-to-advanced/blob/main/notebooks/01-python-fundamentals/04-strings.ipynb)

## Learning objectives

- Create and join strings.
- Pick out single characters and sections.
- Clean text with string methods.

## Introduction

A **string** is text: a name, a label, a DNA sequence. It is a *string* of characters, one after another.

## The idea in plain English

Imagine letters in a row of numbered boxes. Python starts numbering at **0**, not 1. The number is called an **index**.

```text
letter:   M   a   i   z   e
index:    0   1   2   3   4
```

It helps to think of the index as "how many steps from the start".

## Why it matters

Real data is full of messy text, such as `" maize "`, `"Maize"` and `"MAIZE"`. Until you clean them, Python sees three different crops.

## Creating and joining

```python
crop = "Maize"
label = crop + "-" + "07"
print(label)
print("=" * 10)
print(len(crop))
```

Output:

```text
Maize-07
==========
5
```

**Line by line:** single or double quotation marks both work, as long as they match. `+` joins strings. `*` repeats one. `len` (short for length) counts characters.

## Indexing and slicing

```python
crop = "Maize"
print(crop[0])
print(crop[-1])
print(crop[0:3])
```

Output:

```text
M
e
Mai
```

**Line by line:** `[0]` is the first character. `[-1]` is the last, because negative numbers count from the end. `[0:3]` is a **slice**: start at 0 and stop **before** 3.

> **Coming from R?** R counts from 1 and includes the end. Python counts from 0 and leaves the end out. Also, `x[-1]` in R means "all but the first", while in Python it means "the last one".

## String methods

A **method** is a tool that belongs to a value. You write it after a dot.

```python
raw_name = "  MAIZE  "
clean_name = raw_name.strip().lower()
print(clean_name)
print("ATGCCGTA".count("C"))
print("plot_07".replace("_", " "))
```

Output:

```text
maize
2
plot 07
```

**Line by line:** `.strip()` removes spaces from both ends, and `.lower()` then makes the letters small. `.count("C")` counts the Cs. `.replace` swaps one piece of text for another.

## Strings don't change

Methods give you a **new** string and leave the original alone. Keep the result by giving it a name.

```python
crop = "maize"
crop.upper()
print(crop)
crop = crop.upper()
print(crop)
```

Output:

```text
maize
MAIZE
```

The second line made an uppercase copy, but nothing kept it.

## Common mistakes

```python error
print("Plot " + 7)
```

Output:

```text
TypeError: can only concatenate str (not "int") to str
```

"Concatenate" means join. Python won't join text to a number. The next lesson gives the neat solution.

Another is asking for a position that doesn't exist: `"Maize"[5]` gives an `IndexError`, because the last index is 4.

## Practical applications

GC content is the percentage of bases in a DNA sequence that are G or C:

```python
sequence = "ATGCCGTA"
gc_count = sequence.count("G") + sequence.count("C")
print(gc_count / len(sequence) * 100)
```

Output:

```text
50.0
```

## Exercises

**Level 1**

1. If `word = "Sorghum"`, what are `word[0]`, `word[-2]` and `word[0:4]`?
2. Why doesn't `name.strip()` on a line by itself change `name`?

**Level 2**

3. Clean `"  soRGHum "` so that it prints as `Sorghum`. Look up the method `.capitalize()`.
4. The sample code `"GH-2026-014"` always has the same layout. Use slicing to print only the year.

## Challenge

5. Find the percentage of `"ATTTGCAATA"` that is A or T, without counting by hand.

## Summary

Strings are numbered from 0, and slices leave out the end. Methods return new strings, so store the result.

## Further reading

- [String methods](https://docs.python.org/3/library/stdtypes.html#string-methods)

[← Previous](03-numbers.md) | [Stage overview](../README.md) | [Next: Output and f-strings →](05-output-and-f-strings.md)
