# Lesson 5: break and continue

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sir-Rey/python-from-zero-to-advanced/blob/main/notebooks/02-control-flow/05-break-and-continue.ipynb)

## Learning objectives

- Leave a loop early with `break`.
- Skip one item with `continue`.

## Introduction

If you are looking for your keys, you stop once you find them. You don't search the remaining rooms. Loops need the same ability.

## The idea in plain English

- `break`: leave the loop **now**.
- `continue`: skip the rest of **this pass** and go to the next item.

## Why it matters

`break` saves pointless work. `continue` is a tidy way to skip bad records.

## Simple examples

### break

```python
for plot_height in [140, 155, 210, 160]:
    if plot_height > 200:
        print(f"Found a tall one: {plot_height}")
        break
    print(f"Checked {plot_height}")
print("Search over")
```

Output:

```text
Checked 140
Checked 155
Found a tall one: 210
Search over
```

**Line by line:** 140 and 155 fail the test, so "Checked" prints. 210 passes it, and `break` ends the loop at once. 160 is never looked at.

### continue

In many datasets, `-99` marks a missing value:

```python
total = 0
count = 0

for reading in [21, 24, -99, 23]:
    if reading == -99:
        continue
    total += reading
    count += 1

print(f"Mean of {count} readings: {total / count:.1f}")
```

Output:

```text
Mean of 3 readings: 22.7
```

At -99, `continue` jumps straight to the next reading, so it is neither added nor counted. Without that check, the "mean" would be -7.8.

### while True

Here the user typed `maize`, then `quit`:

<!-- stdin: maize|quit -->
```python
while True:
    crop = input("Crop (or quit): ")
    if crop == "quit":
        break
    print(f"Saved {crop}")
```

Output (including what the user typed):

```text
Crop (or quit): maize
Saved maize
Crop (or quit): quit
```

`while True` would run for ever, but `break` provides the exit. This asks for input in one place instead of two.

> **Coming from R?** `break` is the same. `continue` is called `next` in R.

## Common mistakes

- **`continue` before the update in a `while` loop.** The update is skipped, and the loop never ends.
- **Expecting `break` to leave several loops.** It leaves only the one it is in.
- **Code directly after `break` in the same block.** It never runs.

## Practical applications

Stopping at the first failed quality check, skipping blank lines in a file, and simple text menus.

## Exercises

**Level 1**

1. What does this print?

```python exercise
for n in range(1, 6):
    if n == 3:
        continue
    if n == 5:
        break
    print(n)
```

**Level 2**

2. Print the numbers from 1 to 20, skipping multiples of 4.
3. Find the first number above 100 that divides exactly by 17.

## Challenge

4. Give the user three attempts to type the code `seed42`. Print "Access granted" and stop if it is right. After three failures, print "Locked".

## Summary

`break` ends the loop, and `continue` moves to the next item. `while True` with `break` suits menus and repeated input.

## Further reading

- [The Python Tutorial: break and continue Statements](https://docs.python.org/3/tutorial/controlflow.html#break-and-continue-statements)

[← Previous](04-while-loops.md) | [Stage overview](../README.md) | [Next: Nested loops and patterns →](06-nested-loops-and-patterns.md)
