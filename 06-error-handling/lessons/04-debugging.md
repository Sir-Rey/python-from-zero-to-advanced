# Lesson 4: Debugging techniques

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sir-Rey/python-from-zero-to-advanced/blob/main/notebooks/06-error-handling/04-debugging.ipynb)

## Learning objectives

- Find a bug step by step.
- Inspect values with `print` and f-strings.
- Use the VS Code debugger.

## Introduction

**Debugging** is finding out why a program doesn't do what you expect. It isn't guesswork. It works like an experiment: observe, form a hypothesis, test it.

## The idea in plain English

You believe the program does one thing, and it does another. Somewhere between the first line and the last, your belief and reality split. Debugging means finding that point.

## Why it matters

Programmers spend a large share of their time debugging. A method saves hours.

## The method

1. **Repeat it.** Find an input that always shows the problem.
2. **Shrink it.** Use the smallest input that still fails.
3. **Look.** Check the values halfway through. Are they right? Then the bug is later. Wrong? It is earlier.
4. **Explain** the cause before you change anything.
5. **Fix it** and run it again. Keep the failing case as a test.

## Simple examples

### The f-string trick

```python
length_m = 5
width_m = 3
print(f"{length_m=} {width_m=}")
print(f"{length_m * width_m=}")
```

Output:

```text
length_m=5 width_m=3
length_m * width_m=15
```

Adding `=` shows the expression **and** its value.

### Look inside a loop

This should count the plants above 150 cm. The answer should be 2:

```python
heights = ["160", "95", "170"]
count = 0
for height in heights:
    if height > "150":
        count += 1
print(count)
```

Output:

```text
3
```

It says 3. Let's look:

```python continue
for height in heights:
    print(f"{height=} {type(height)=} {height > '150'=}")
```

Output:

```text
height='160' type(height)=<class 'str'> height > '150'=True
height='95' type(height)=<class 'str'> height > '150'=True
height='170' type(height)=<class 'str'> height > '150'=True
```

The quotation marks give it away: the heights are text. `"95" > "150"` is true because text is compared one character at a time, and 9 comes after 1. Now fix it:

```python continue
count = 0
for height in heights:
    if float(height) > 150:
        count += 1
print(count)
```

Output:

```text
2
```

## More examples

### See hidden characters with repr

```python
variety = "A "
print(variety == "A")
print(f"{variety!r}")
print(variety.strip() == "A")
```

Output:

```text
False
'A '
True
```

On screen, `A` and `A ` look the same. `!r` adds quotation marks and reveals the space.

### Check halfway

This should give the mean of the valid readings:

```python
readings = [20, -99, 22, 24]
valid = [r for r in readings if r != 99]
print(f"{valid=}")
mean = sum(valid) / len(valid)
print(f"{mean=}")
```

Output:

```text
valid=[20, -99, 22, 24]
mean=-8.25
```

`valid` is already wrong, so the bug is on or before that line: the filter says `99`, not `-99`.

```python continue
valid = [r for r in readings if r != -99]
assert min(valid) >= 0, f"unexpected value in {valid}"
print(sum(valid) / len(valid))
```

Output:

```text
22.0
```

### A shared list

```python
field = [[0] * 3] * 2
field[0][0] = 9
print(field)
print(field[0] is field[1])
```

Output:

```text
[[9, 0, 0], [9, 0, 0]]
True
```

We changed one row, but both changed. `is` asks whether two names refer to the **same object**. They do: `* 2` repeated the same inner list. Build separate rows instead:

```python
field = [[0] * 3 for row in range(2)]
field[0][0] = 9
print(field)
```

Output:

```text
[[9, 0, 0], [0, 0, 0]]
```

### An off-by-one bug

```python
sequence = "ATGAAATAG"
codons = [sequence[i : i + 3] for i in range(0, len(sequence) - 3, 3)]
print(codons)
print(f"{list(range(0, len(sequence) - 3, 3))=}")
```

Output:

```text
['ATG', 'AAA']
list(range(0, len(sequence) - 3, 3))=[0, 3]
```

A codon is a group of three bases, and the last one (`TAG`) is missing. The starting positions should include 6, so the range ends too early:

```python continue
codons = [sequence[i : i + 3] for i in range(0, len(sequence) - 2, 3)]
print(codons)
```

Output:

```text
['ATG', 'AAA', 'TAG']
```

### Test with a known answer

```python
def to_celsius(fahrenheit):
    return fahrenheit - 32 * 5 / 9


print(to_celsius(212))
print(to_celsius(32))
```

Output:

```text
194.22222222222223
14.222222222222221
```

Boiling water is 100 and freezing is 0, so the function is wrong. The brackets are missing:

```python
def to_celsius(fahrenheit):
    return (fahrenheit - 32) * 5 / 9


assert to_celsius(212) == 100
assert to_celsius(32) == 0
print("Correct")
```

Output:

```text
Correct
```

## The VS Code debugger

A **debugger** pauses your program so you can look around inside it. Save this as `debug_me.py`:

```python exercise
def total_rain(days):
    total = 0
    for day in days:
        total = day
    return total


print(total_rain([5, 10, 2]))
```

1. Click to the left of line 4's number. A red dot appears: a **breakpoint**, where the program will pause.
2. Press `F5` and choose **Python File** if asked.
3. The program pauses before line 4. The **Variables** panel shows `day` and `total`.
4. Press `F10` (**Step Over**) to run one line at a time. Watch `total`.
5. Instead of growing, `total` is replaced on each pass. The line should be `total += day`.
6. Press `Shift+F5` to stop.

VS Code notebooks can do this too: open the menu next to a cell's run button and choose **Debug Cell**.

**In Colab**, after a cell fails, run `%debug` in a new cell. Type a variable's name to see its value, and `q` to quit. For most bugs, f-strings with `=` are quicker.

## Common mistakes

- **Changing several things at once.**
- **Not restarting a notebook.** Old variables can hide a bug, or cause one.
- **Debugging while tired.** Explain the code aloud, line by line, to a friend or a rubber duck. It works surprisingly well.

> **Coming from R?** A breakpoint works like `browser()`.

## Practical applications

Checking each step of an analysis pipeline before you trust the final number.

## Exercises

**Level 1**

1. What does `print(f"{x=}")` show when `x` is 5?
2. Halfway through the program the values are correct. Where is the bug?

**Level 2**

3. This should print `['maize', 'rice']`. Use `!r` to find out why it doesn't, then fix it:

```python exercise
crops = ["maize\n", "weed\n", "rice\n"]
print([crop for crop in crops if crop != "weed"])
```

4. This should print 60. Find the bug by printing values inside the loop:

```python exercise
values = [10, 20, 30]
total = 0
for i in range(1, len(values)):
    total += values[i]
print(total)
```

## Challenge

5. This function should return the second-largest **different** value. It fails for `[5, 5, 3]`. Find out why, fix it and add three tests.

```python exercise
def second_largest(values):
    return sorted(values)[-2]


print(second_largest([5, 5, 3]))
```

## Summary

Repeat, shrink, look, explain, fix. Use `f"{x=}"` and `!r` to see what is really there.

## Further reading

- [VS Code: Python debugging](https://code.visualstudio.com/docs/python/debugging)

[← Previous](03-else-finally-raise.md) | [Stage overview](../README.md) | [Next: Defensive code →](05-defensive-code.md)
